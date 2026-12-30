import csv,math,statistics as st
from scipy.stats import binom,norm
R=lambda f:list(csv.DictReader(open(f)))
def W(f,rows):
    with open(f,'w',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
see=lambda n,p=.001:-math.expm1(n*math.log1p(-p))
def best(n,b,d=.001,a=.05):
    k=int(binom.isf(a,n,b));r=(a-binom.sf(k,n,b))/binom.pmf(k,n,b)
    return float(binom.sf(k,n,b+d)+r*binom.pmf(k,n,b+d))
zero=lambda n:1-.05**(1/n)
def newc(a,n,b,m,z=norm.ppf(.95)):
    def w(x,n):
        p=x/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
    p,l,u=w(a,n);q,L,U=w(b,m);return p-q+math.sqrt((u-p)**2+(q-L)**2)
def twoarm(p0,p1,pw=.8,a=.05):
    return math.ceil((norm.ppf(1-a)+norm.ppf(pw))**2*(p0*(1-p0)+p1*(1-p1))/(p1-p0)**2)
out=[]
def say(*x):
    s=' '.join(map(str,x));print(s);out.append(s)
# --- Frame A corrected
A={r['ref']:r for r in R('frame_a_original.csv')};rows=[]
for v in R('frame_a_v2.csv'):
    o=A[v['ref']];assert o['unit']=='participant'
    n=278 if v['ref']=='58' else int(o['n'])
    rows.append(dict(ref=v['ref'],lead=o['lead'],year=o['year'],total_draft=o['n'],total_corrected=n,**{k:v[k] for k in ['ai_arm','arm_basis','read','harm_method','reassuring','note']}))
assert len(rows)==50
for r in rows:
    n=int(r['ai_arm']);r['see_1_in_1000_total']=see(r['total_corrected']);r['see_1_in_1000_ai_arm']=see(n);r['power_01_vs_02_total']=best(r['total_corrected'],.001);r['power_01_vs_02_ai_arm']=best(n,.001);r['power_1_vs_11_ai_arm']=best(n,.01)
W('out_frame_a.csv',rows)
c=lambda f:sum(1 for r in rows if f(r))
say('FRAME A n=50 | median total',st.median(r['total_corrected'] for r in rows),'median AI arm',st.median(int(r['ai_arm']) for r in rows))
say('median chance of seeing 1/1000: total',round(st.median(r['see_1_in_1000_total'] for r in rows),4),'AI arm',round(st.median(r['see_1_in_1000_ai_arm'] for r in rows),4))
say('>=80% see: total',c(lambda r:r['see_1_in_1000_total']>=.8),'AI arm',c(lambda r:r['see_1_in_1000_ai_arm']>=.8),[r['lead'] for r in rows if r['see_1_in_1000_ai_arm']>=.8])
say('>=80% 0.1v0.2: total',c(lambda r:r['power_01_vs_02_total']>=.8),'AI arm',c(lambda r:r['power_01_vs_02_ai_arm']>=.8),[r['lead'] for r in rows if r['power_01_vs_02_ai_arm']>=.8])
F=[r for r in rows if r['read']=='full'];say('full text read',len(F),'harm method',{k:sum(r['harm_method']==k for r in F) for k in ['yes','partial','none']})
Q=[r for r in F if r['reassuring']=='1'];say('reassuring among full text',len(Q),{k:sum(r['harm_method']==k for r in Q) for k in ['yes','partial','none']},[r['lead'] for r in Q])
# --- Claims
C=R('claims.csv')
for r in C:
    x1,n1=int(r['x1']),int(r['n1'])
    if r['kind']=='zero':u=zero(n1)
    elif r['kind']=='compare':u=newc(x1,n1,int(r['x0']),int(r['n0']))
    else:
        se=(math.log(1.79)-math.log(.44))/(2*norm.ppf(.975));u=int(r['x0'])/int(r['n0'])*(math.exp(math.log(.89)+norm.ppf(.95)*se)-1)
    r['largest_excess_not_excluded_per_1000']=round(1000*u,2);r['excludes_1_in_100']=int(u<.01);r['excludes_1_in_1000']=int(u<.001)
C.sort(key=lambda r:r['largest_excess_not_excluded_per_1000']);W('out_claims.csv',C)
say('\nCLAIMS n',len(C),'cannot exclude 1/1000:',sum(not r['excludes_1_in_1000'] for r in C),'cannot exclude 1/100:',sum(not r['excludes_1_in_100'] for r in C),'median bound /1000',st.median(r['largest_excess_not_excluded_per_1000'] for r in C))
say('methods',{k:sum(r['harm_method']==k for r in C) for k in ['yes','partial','none','not visible']})
for r in C:say(r['study'],r['frame'],r['largest_excess_not_excluded_per_1000'],r['harm_method'])
# --- Large trials
L=R('large_trials.csv')
for r in L:
    n,a=int(r['nominal']),int(r['ai_arm']);e=int(r['contact']) if r['contact'] else None
    for lab,m in [('total',n),('ai_arm',a),('contact',e)]:
        r['see_'+lab]=see(m) if m else '';r['p01_02_'+lab]=best(m,.001) if m else '';r['p1_11_'+lab]=best(m,.01) if m else ''
W('out_large_trials.csv',L)
say('\nLARGE n',len(L),'not in draft',sum(r['in_draft']=='0' for r in L))
for lab in ['total','ai_arm','contact']:
    S=[r for r in L if r['see_'+lab]!='']
    say(lab,'known',len(S),'see',sum(r['see_'+lab]>=.8 for r in S),'0.1v0.2',sum(r['p01_02_'+lab]>=.8 for r in S),'1.0v1.1',sum(r['p1_11_'+lab]>=.8 for r in S),[r['trial'] for r in S if r['p1_11_'+lab]>=.8])
K=[r for r in L if r['contact']]
say('same',len(K),'trials with contact count: 0.1v0.2 total/arm/contact',*[sum(r['p01_02_'+l]>=.8 for r in K) for l in ['total','ai_arm','contact']])
FL=[r for r in L if r['read'].startswith('full')];say('full text',len(FL),{k:[r['trial'] for r in FL if r['harm_method']==k] for k in ['yes','partial','none']})
say('\nTWO-ARM per arm 80%, one-sided 5%:',{f'{a} vs {b}':twoarm(a,b) for a,b in [(.001,.002),(.01,.011),(.05,.051)]})
say('best known-background thresholds check: 8764',round(best(8764,.001),4),'63875',round(best(63875,.01),4))
open('results.txt','w').write('\n'.join(out))
