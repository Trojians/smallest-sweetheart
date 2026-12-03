import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
for f in os.listdir('/input'):
 c=json.load(open('/input/'+f));m=c['message'];w={x.lower()for x in W(m)if len(x)>2};r=[]
 for h in c['history']:
  if h[0]=='u':
   t=h[6:]
   if any(len(x)>2 and x.lower()in w for x in W(t)):
    for n in N(t):
     if n not in r:r.append(n)
 s=[c['name'],M[c['mood']],'i','am','here']+r+[str(len(m))]
 open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':' '.join(s),'remember':N(m)})+'\n')
