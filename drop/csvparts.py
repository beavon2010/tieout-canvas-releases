import json,subprocess,time,sys,os
EXE,CSV,D=sys.argv[1],sys.argv[2],sys.argv[3]
Q13=json.load(open('q_round13.json'));Q12=json.load(open('q_round12.json'))
one13=Q13[0]['sql'].replace('{CSV}',CSV);one12=Q12[0]['sql'].replace('{CSV}',CSV)
rc=one13[one13.index('read_csv('):]
rc=rc[:rc.index(')',rc.index('strict_mode'))+1]
def run(label,sql,pre=''):
    out=os.path.join(D,'part.parquet').replace('\\','/');t=time.time()
    p=subprocess.run([EXE,':memory:','-bail'],input=(pre+f"COPY ({sql}) TO '{out}' (FORMAT parquet, COMPRESSION zstd, COMPRESSION_LEVEL 1);").encode(),capture_output=True,creationflags=0x08000000)
    print(f"{label:58s}{time.time()-t:7.1f}s",(p.stderr.decode()[:80] if p.returncode else ''),flush=True)
    os.path.exists(out) and os.remove(out)
run('plain parallel read, all text (no trim, no numbers)',f"SELECT * FROM {rc}")
run('plain parallel read, count only (no write)',f"SELECT count(*) FROM {rc}")
run('full single pass as 0.7.87 does it',one13)
run('same, without keeping row order',one13,"SET preserve_insertion_order=false;")
run('full single pass as 0.7.86 did it (one thread)',one12)
