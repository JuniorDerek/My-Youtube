import re,json,numpy as np,sys
sys.path.insert(0,'/tmp/c2/al')
import galign as g
T="""Early in nineteen eighteen, a young officer on an American Navy ship looked along her deck, and saw it bending. The middle was rising and falling with the waves. He went and told the captain. The captain shrugged. Son, he said, she'll last as long as we do. He was right. Weeks later, that ship left the island of Barbados with three hundred and six people on board. She was longer than a football field. She was due home in nine days. She never arrived. No call for help. No lifeboat. No body. The Navy searched, and found nothing at all. Then an American official in Barbados sent Washington a message about that captain. It contained these words: I fear fate worse than sinking. People have blamed the Germans, a mutiny, the Bermuda Triangle, and even a giant octopus. But the strangest part of this file isn't how she vanished. It's what people already knew before she did."""
cl=[c.replace("'","") for c in re.split(r'(?<=[,:.])\s+',T)]
vo=g.rd(['-i','/tmp/c2/vo/p1.wav'])
w,R=g.align(vo,0,cl,.6,('rms','kal16','awb'))
t=np.median(R,0);e=np.ptp(R,0)/2;k=0
for c in cl:
    n=len(c.split());print(f'{t[k]:6.2f} ±{max(e[k:k+n]):.2f}',c,[round(float(x),2) for x in t[k:k+n]]);k+=n
json.dump([w,t.tolist(),e.tolist()],open('p1.json','w'))
