import json,subprocess,time,sys,os
EXE,CSV,D=sys.argv[1],sys.argv[2],sys.argv[3]
one=json.load(open('q_round13.json'))[0]['sql'].replace('{CSV}',CSV)
out=os.path.join(D,'part.parquet').replace('\\','/')
for label,opt in [('zstd level 1 (now)','COMPRESSION zstd, COMPRESSION_LEVEL 1'),('snappy','COMPRESSION snappy'),('uncompressed','COMPRESSION uncompressed'),('zstd 1, bigger blocks (1M rows)','COMPRESSION zstd, COMPRESSION_LEVEL 1, ROW_GROUP_SIZE 1000000'),('zstd 1, no dictionaries','COMPRESSION zstd, COMPRESSION_LEVEL 1, DICTIONARY_SIZE_LIMIT 1')]:
    t=time.time();p=subprocess.run([EXE,':memory:','-bail'],input=f"COPY ({one}) TO '{out}' (FORMAT parquet, {opt});".encode(),capture_output=True,creationflags=0x08000000)
    sz=os.path.getsize(out)/1e6 if os.path.exists(out) else 0
    print(f"{label:36s}{time.time()-t:7.1f}s {sz:7.0f} MB",(p.stderr.decode()[:90] if p.returncode else ''),flush=True)
    os.path.exists(out) and os.remove(out)
