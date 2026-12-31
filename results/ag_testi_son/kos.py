import csv,json,subprocess,sys,time,datetime as dt
from pathlib import Path
R=Path('C:/Users/isikh/Desktop/toplanti_asistani');O=R/'results/ag_testi_son'
V=[r['video_id'] for r in csv.DictReader(open(O/'videolar.csv',encoding='utf-8-sig'))]
def tamam(v):
    f=O/f'{v}_rapor.json'
    if not f.exists(): return False
    d=json.loads(f.read_text(encoding='utf-8'));return d['notes_status']=='ok' and d['slides_status']=='ok'
print('kod',subprocess.run(['git','rev-parse','--short','HEAD'],cwd=R,capture_output=True,text=True).stdout.strip(),'src degisikligi:',subprocess.run(['git','status','--short','src'],cwd=R,capture_output=True,text=True).stdout.strip() or 'yok',flush=True)
for tur in range(1,4):
    ardisik=0
    for v in V:
        if tamam(v): continue
        t=time.time()
        p=subprocess.run([str(R/'.venv/Scripts/python.exe'),'src/single_test.py','https://www.youtube.com/watch?v='+v,'--output-dir',str(O)],cwd=R,stdout=open(O/'cache'/f'{v}_tur{tur}.log','w'),stderr=subprocess.STDOUT)
        ok=tamam(v);print(dt.datetime.now().strftime('%H:%M'),'tur',tur,v,'ok' if ok else f'EKSIK cikis={p.returncode}',round(time.time()-t),'sn',flush=True)
        ardisik=0 if ok else ardisik+1
        if ardisik>=3: print('3 ardisik hata, duruyor',flush=True);sys.exit(1)
print('biten',sum(map(tamam,V)),'/',len(V))
