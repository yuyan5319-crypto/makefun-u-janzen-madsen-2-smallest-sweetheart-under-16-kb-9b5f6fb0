import json,glob,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!=w.lower()]
M=dict(happy='yay',sad='hug',tired='nap',anxious='safe',angry='vent',excited='hype',lonely='alone',bored='game')
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
p=glob.glob(I+'/*.in')[0]
d=json.load(open(p,'rb'))
o=O+p[len(I):-3]+'.out'
n,m,h,s=d.values()
w={x.lower()for x in W(s)if x[2:]}
r=[];v=''
for x in h:
 y=x[6:]
 if x[0]=='u'and set(W(y.lower()))&w:r+=N(y)
 elif x[0]=='c':v=y[5:]
r=[*dict.fromkeys(r)]
t=n+' '+M[m]+'!I remember '+' and '.join(r)
if v and W(t.lower())==W(v.lower()):t+=' again'
open(o,'w').write(json.dumps({'reply':t,'remember':N(s)})+'\n')
