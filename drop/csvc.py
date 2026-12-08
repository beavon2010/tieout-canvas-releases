import json,subprocess,time,sys,os
EXE,CSV=sys.argv[1],sys.argv[2]
one=json.load(open('q_round13.json'))[0]['sql'].replace('{CSV}',CSV)
ser=one.replace("strict_mode=false)","strict_mode=false,null_padding=true,parallel=false)")
for label,q in [('work only, parallel read','SELECT max(COLUMNS(*)) FROM ('+one+')'),('work only, one-thread read','SELECT max(COLUMNS(*)) FROM ('+ser+')'),('work only, parallel, threads=8 set','SET threads=8; SELECT max(COLUMNS(*)) FROM ('+one+')')]:
    t=time.time();p=subprocess.run([EXE,':memory:','-bail','-json'],input=(q+';').encode(),capture_output=True,creationflags=0x08000000)
    print(f"{label:40s}{time.time()-t:7.1f}s",(p.stderr.decode()[:90] if p.returncode else ''),flush=True)
p=subprocess.run([EXE,':memory:','-json'],input=b"SELECT current_setting('threads') AS t;",capture_output=True);print('threads',p.stdout.decode().strip())
