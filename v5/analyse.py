"""Compares harm reporting in AI and non-AI trials. Needs scipy. Run in this folder."""
import csv,math
from scipy.stats import fisher_exact
D=list(csv.DictReader(open('trials.csv')));z=1.959964
assert len({r['pmcid'] for r in D})==len(D)
def w(x,n):
    p=x/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
def cmp(name,f,A,C):
    x,n,y,m=sum(map(f,A)),len(A),sum(map(f,C)),len(C);p,l,u=w(x,n);q,L,U=w(y,m);d=p-q
    lo=d-math.hypot(p-l,U-q);hi=d+math.hypot(u-p,q-L)
    print(f"  {name}: AI {x}/{n} ({100*p:.1f}%), non-AI {y}/{m} ({100*q:.1f}%), diff {100*d:.1f} pts (95% CI {100*lo:.1f} to {100*hi:.1f}), P={fisher_exact([[x,n-x],[y,m-y]])[1]:.3f}")
yes=lambda k:lambda r:r[k]=='yes'
M=[('method clear',yes('methods')),('method clear or partial',lambda r:r['methods']!='no'),('results by group',yes('by_arm')),('reassuring',yes('reassuring')),('reassuring, method not clear',lambda r:r['reassuring']=='yes' and r['methods']!='yes'),('reassuring, no method',lambda r:r['reassuring']=='yes' and r['methods']=='no'),('power limit',yes('power_limit'))]
def run(t,S):
    print(t);A=[r for r in S if r['group']=='AI'];C=[r for r in S if r['group']=='Control']
    for n,f in M: cmp(n,f,A,C)
run('ALL TRIALS',D)
for d in ['digital','clinical','endoscopy']: run('DOMAIN '+d,[r for r in D if r['domain']==d])
run('EXCLUDING RULE-BASED AI',[r for r in D if r['ai_type']!='rule'])
run('ONLY ml/llm AI',[r for r in D if r['group']=='Control' or r['ai_type'] in('ml','llm')])
run('ONLY TRIALS READ TWICE (includes every trial with a positive code, so not a random subset)',[r for r in D if r['read_twice']=='yes'])
# domain-stratified (Mantel-Haenszel) risk difference
print('MANTEL-HAENSZEL RISK DIFFERENCE ACROSS DOMAINS')
for n,f in M[:6]:
    num=den=v=0
    for d in ['digital','clinical','endoscopy']:
        A=[f(r) for r in D if r['domain']==d and r['group']=='AI'];C=[f(r) for r in D if r['domain']==d and r['group']=='Control']
        a,n1,c,n0=sum(A),len(A),sum(C),len(C);W=n1*n0/(n1+n0);num+=W*(a/n1-c/n0);den+=W;v+=W*W*(a*(n1-a)/n1**3+c*(n0-c)/n0**3)
    rd=num/den;se=math.sqrt(v)/den;print(f"  {n}: {100*rd:.1f} pts (95% CI {100*(rd-z*se):.1f} to {100*(rd+z*se):.1f})")
S=[r for r in D if r['reassuring']=='yes'];k=lambda S,v:sum(r['methods']==v for r in S)
print('OVERALL',len(D),*[f'methods {v} {k(D,v)}' for v in('yes','partial','no')],'| reassuring',len(S),*[f'{v} {k(S,v)}' for v in('yes','partial','no')])
for v in('yes','partial','no'):
    T=[r for r in D if r['methods']==v];a=sum(r['by_arm']=='yes' for r in T);p,l,u=w(a,len(T));print(f'  results by group when method={v}: {a}/{len(T)} ({100*p:.1f}%, {100*l:.1f} to {100*u:.1f})')
print('  neither method nor any harm result or statement:',*[(g,sum(r['methods']=='no' and r['by_arm']=='no' and r['reassuring']=='no' for r in D if r['group']==g)) for g in('AI','Control')])
print('  power_limit yes:',[r['pmcid'] for r in D if r['power_limit']=='yes'],'unknown:',[r['pmcid'] for r in D if r['power_limit']=='unknown'])
for t in ('ml','llm','rule','unclear'):
    T=[r for r in D if r['ai_type']==t];print('  AI type',t,len(T),'method clear',k(T,'yes'),'reassuring',sum(r['reassuring']=='yes' for r in T))
