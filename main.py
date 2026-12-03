import json,os,re
os.umask(0o22)
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 c=json.load(open(I+'/'+f));m=c['message'];w={x.lower()for x in W(m)if len(x)>2};r=[]
 for h in c['history']:
  if h[0]=='u':
   t=h[6:]
   if any(len(x)>2 and x.lower()in w for x in W(t)):
    for n in N(t):
     if n not in r:r.append(n)
 s=[c['name'],M[c['mood']],'i','am','here']+r+[str(len(m))]
 open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':' '.join(s),'remember':N(m)})+'\n')
