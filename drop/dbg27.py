import json,sys,os,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
EXE,CSV,STAGE=sys.argv[1],sys.argv[2],sys.argv[3]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'replay.py')).read()
exec(src.split('T0=time.time()')[0].replace("Q=json.load(open(sys.argv[5] if len(sys.argv)>5 else os.path.join(os.path.dirname(__file__),'queries.json')))","Q=json.load(open('q_round13.json'))"))
os.makedirs(STAGE,exist_ok=True)
for i,x in enumerate(Q[:30]):
    sql=x['sql'].replace('{CSV}',CSV).replace('{STAGE}',STAGE)
    if x['cmd']=='duck_stage':
        out=STAGE+'/'+x['out']
        if not os.path.exists(out): run(f"COPY ({sql.strip().rstrip(';')}) TO '{out}' (FORMAT parquet, COMPRESSION zstd, COMPRESSION_LEVEL 1)")
    elif i in (27,29):
        q=sql.strip().rstrip(';');cols=run('DESCRIBE '+q)
        a=fetch_file(q,cols,200001);b=run(f'SELECT * FROM ({q}) LIMIT 200001')
        print(i,'types',[c['column_type'] for c in cols][:12])
        for k in b[0]:
            if a[0].get(k)!=b[0][k] or type(a[0].get(k))!=type(b[0][k]): print('  DIFF',k,repr(a[0].get(k)),'| printed',repr(b[0][k]))
