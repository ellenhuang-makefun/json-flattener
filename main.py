import os,json
E=os.environ.get
i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
s=[(json.load(open(i+'/'+f)),'')];r=[]
while s:
 v,p=s.pop()
 if type(v)in(dict,list):
  s+=[(x,p+'.'+str(k)if p else str(k))for k,x in(v.items()if type(v)==dict else enumerate(v))]
 else:r+=[(p,v if type(v)==str else'null'if v is None else str(v).lower())]
open(o+'/'+f[:-2]+'out','w').write('\n'.join(a+'='+b for a,b in sorted(r)))
