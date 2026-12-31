import re,importlib,sys
sys.path.insert(0,'/tmp/c2');A=sys.argv;sys.argv=['x','n']
for n in range(2,8):
    m=importlib.import_module(f'pt{n}');s=open(f'pt{n}.py').read();B=dict(re.findall(r'^def (\w+)\(v,u,d\):((?:.*\n)(?:[ \t]+.*\n)*)',s,re.M));S=m.scene.shots
    for i,(a,f) in enumerate(S):
        b=S[i+1][0] if i+1<len(S) else m.LEN
        for q in re.findall(r"\bt\((?:'[^']*'|\"[^\"]*\")(?:,\d+)?\)",B.get(f.__name__,'')):
            x=eval(q,{'t':m.t})
            if not a-.06<=x<=b:print(n,f.__name__,f'{a:.1f}-{b:.1f}',q,round(x,2))
