"""Python 3.10+ standard library. Run from this directory."""
import csv,math,statistics as st
from collections import Counter
def read(name,sep=','):
 with open(name,encoding='utf8') as f:return list(csv.DictReader(f,delimiter=sep))
def save(name,rows):
 with open(name,'w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
L=read('legacy.csv');R=read('review.psv','|')
assert [int(r['id']) for r in R]==list(range(1,23))==[int(r['id']) for r in L]
D=[dict(a,**b) for a,b in zip(L,R)]
for r in D:
 r['disposition']='outside zero rows' if r['kind']!='zero' else 'objective' if r['id']=='11' else 'assumed zero' if r['id'] in ['2','12'] else 'scope-limited'
save('ledger.csv',D)
print(Counter(r['speech'] for r in D),Counter(r['disposition'] for r in D))
def wilson(x,n):
 z=st.NormalDist().inv_cdf(.975);p=x/n
 c=(p+z*z/(2*n))/(1+z*z/n);h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
 return p,c-h,c+h
out=[]
for label,a,n,b,m in [('drug reactions',14,120,13,120),('any adverse event',66,183,21,185)]:
 p,l,u=wilson(a,n);q,L0,U=wilson(b,m);d=p-q
 lo=d-math.hypot(p-l,U-q);hi=d+math.hypot(u-p,q-L0)
 assert lo<d<hi
 out.append(dict(endpoint=label,x=a,n=n,y=b,m=m,risk1=p,risk0=q,rd=d,lower95=lo,upper95=hi,rr=p/q))
 print(label,[round(100*t,3) for t in (p,q,d,lo,hi)],p/q)
save('comparisons.csv',out)
Z=[]
for r in D:
 if r['disposition']!='scope-limited':continue
 n=int(r['n1']);v=-math.expm1(math.log(.05)/n)
 assert abs((1-v)**n-.05)<1e-10
 for q in (1,.75,.5,.25,.1):
  Z.append(dict(id=r['id'],study=r['study'],legacy_n=n,assumed_detection=q,scenario_upper_per_1000=1000*min(1,v/q),below_1_per_1000=int(v/q<.001),below_10_per_1000=int(v/q<.01)))
save('zero_scenarios.csv',Z)
for q in (1,.75,.5,.25,.1):
 s=[r for r in Z if r['assumed_detection']==q]
 print(q,len(s),sum(r['below_1_per_1000'] for r in s),sum(r['below_10_per_1000'] for r in s))
A=read('frame_a_v2.csv');B=read('large_trials.csv')
assert len(A)==50 and len(B)==29
for r in A:
 r['audit']='hold' if r['ref'] in ('52','72','38') or r['arm_basis']!='paper' else 'unverified'
 r['reason']={'52':'High-risk across periods conflicts with imputed arm.','72':'Study identity unresolved.','38':'AI eligibility unresolved.'}.get(r['ref'],r['arm_basis'])
save('frame_flags.csv',A)
stages=['exams','screen','image','visible','','attended','positive','','cross-period','','accepted','','positive','positive','','image','visible','','use','','image','procedure','procedure','ranked','procedure','','','procedure','procedure']
assert len(B)==len(stages)
for r,stage in zip(B,stages):
 assert bool(stage)==bool(r['contact'])
 r['stage']=stage or 'missing';r['action']='hold Manz' if stage=='cross-period' else 'verify exposure, unit and endpoint'
save('large_flags.csv',B)
K=[r for r in B if r['contact']]
for subset in [K,[r for r in K if r['stage']!='cross-period']]:
 print('v2 threshold diagnostic only',len(subset),[sum(int(r[k])>=8764 for r in subset) for k in ('nominal','ai_arm','contact')])
a,n,b,m=66,183,21,185
extra=math.ceil(m*a/n)-b
assert (b+extra-1)/m<a/n<=(b+extra)/m
print('additional comparison participants to remove observed gap',extra)
print('equal true risks detection ratio',a*m/(b*n),'maximum comparator detection under equality',b*n/(a*m))
save('reader_form.csv',[dict(id=r['id'],study=r['study'],source=r['url'],other=r['extra'],reader='',article_version='',page_section='',full_sentence_and_context='',report_or_objective='',claim_category='',harm_definition='',time_window='',ascertainment='',protocol_checked='',supplement_checked='',unit='',arm_counts='',outcome_counts='',effect_scale_and_CI='',design_adjustment='',matching_evidence='',justification='',unresolved='') for r in D])

# Attendance sensitivity. Counts of missed events are additional people,
# never extra episodes among participants who already reported an event.
ai,h=read('visits.csv')
assert [int(ai['allocated']),int(ai['any_event']),int(h['allocated']),int(h['any_event'])]==[n,a,m,b]
v6,v12=m-int(h['visit6']),m-int(h['visit12'])
def gap(k):return 100*(a/n-(b+k)/m)
both_lo=max(0,v6+v12-m);both_hi=min(v6,v12)
scenarios=[]
for z in range(both_lo,both_hi+1):
 union=v6+v12-z
 k=min(union,m-b)
 scenarios.append(dict(miss_both=z,miss_any=union,max_new_people=k,
                       lower_point_gap_pp=gap(k),could_erase=int(k>=extra)))
save('overlap.csv',scenarios)
print('12-month absence only',v12, gap(v12),'points; additional attendees required',extra-v12)
print('either absence',scenarios[-1]['miss_any'],scenarios[0]['miss_any'],
      'max overlap compatible with erasure',max(r['miss_both'] for r in scenarios if r['could_erase']))
bounds=[]
for label,miss in [('12 months',lambda t:int(t['allocated'])-int(t['visit12'])),
                   ('either visit',lambda t:min(int(t['allocated']),2*int(t['allocated'])-int(t['visit6'])-int(t['visit12']))),
                   ('unrestricted',lambda t:int(t['allocated'])-int(t['any_event']))]:
 lo=gap(min(m-b,miss(h)));hi=gap(0)+100*min(n-a,miss(ai))/n
 bounds.append(dict(missing_allowed=label,lower_pp=lo,upper_pp=hi))
save('bounds.csv',bounds)
print(bounds)
fixed=read('fixed_frame.csv')
assert [int(x['wilhelm_ref']) for x in fixed]==[38,40,43,45,47,49,50,52]
for x in fixed:
 x['chance_at_001']=1-(1-.001)**int(x['intervention_n'])
save('fixed_results.csv',fixed)
print('Fixed-frame chance >=80%', [x['lead'] for x in fixed if x['chance_at_001']>=.8])
