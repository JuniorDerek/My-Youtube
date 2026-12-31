import sys,json,importlib;n=int(sys.argv[1]);sys.path.insert(0,'/tmp/c2');sys.argv=['x','n'];m=importlib.import_module(f'pt{n}');g=m.__dict__
rec=[];cur=[None]
def wrap(name,f):
    def w(*a,**k):
        if name in('big',):rec.append(('big',a[1],a[2]))
        elif name=='mid':rec.append(('mid',a[1],a[2]))
        elif name=='stamp':rec.append(('stamp',a[1],a[2]))
        elif name=='page':
            for l in a[1]:rec.append(('type',l[1],l[2],l[3]))
            for q in k.get('strikes',())or():rec.append(('strike',list(map(float,[z for z in q if isinstance(z,(int,float))]))))
            for q in k.get('marks',())or():rec.append(('mark',list(map(float,q))))
        elif name in('ring','tri'):rec.append((name,'k',float(a[2] if name=='tri' else a[4])))
        else:rec.append(('bed',name,a[0] if a and isinstance(a[0],str) else ''))
        return f(*a,**k)
    return w
_A=g['A']
def A2(v,t0,*r,**k):rec.append(('A','txt',float(t0)));return _A(v,t0,*r,**k)
g['A']=A2
for q in('big','mid','stamp','page','ring','tri','seaf','F_','waves','map2','mapv','ship2','deep','film','black','paperbg'):
    if q in g:g[q]=wrap(q,g[q])
S=m.scene.shots;out=[]
for i,(t,f) in enumerate(S):
    b=S[i+1][0] if i+1<len(S) else m.LEN;a=max(t,-.6);rec.clear();m.scene(b-.05);r=[list(x) for x in rec];d=dict(a=a,b=b,f=f.__name__,ev=[x for x in r if x[0] not in('ring','tri','bed')],bed=sorted({(x[1]+':'+x[2]) for x in r if x[0]=='bed'}))
    for nm in('ring','tri'):
        if any(x[0]==nm for x in r):
            v=a;st=None
            while v<b:
                rec.clear();m.scene(v);k=[x[2] for x in rec if x[0]==nm]
                if k and .0<k[0]<1:st=v;break
                if k and k[0]>=1:break
                v+=.2
            if st is not None:d['ev'].append([nm,'',st])
    for e in d['ev']:
        if isinstance(e[2] if len(e)>2 else None,float) and not a-.05<=e[2]<=b:print('!!!',n,f.__name__,a,b,e)
    d['ev']=[e for e in d['ev'] if e[0]!='A' or 1]
    out.append(d)
json.dump(out,open(f'/tmp/c2/ev{n}.json','w'))
print(n);[print(f"{d['a']:.1f}-{d['b']:.1f} {d['bed']} "+'; '.join(f"{e[0]} {e[1]} {e[2] if len(e)>2 else ''}"[:60] for e in d['ev'])) for d in out]
