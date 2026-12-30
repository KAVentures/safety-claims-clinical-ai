import csv,math,statistics
from pathlib import Path
import subprocess,sys
names=['overlap.csv','bounds.csv','fixed_results.csv','comparisons.csv','zero_scenarios.csv','ledger.csv','frame_flags.csv','large_flags.csv','reader_form.csv']
saved=[Path(f).read_bytes() for f in names]
assert subprocess.check_output([sys.executable,'audit.py'])==Path('results.txt').read_bytes()
assert saved==[Path(f).read_bytes() for f in names]
# Independently invert the score inequality via bisection.
def edge(x,n,e):
 p=x/n;z=statistics.NormalDist().inv_cdf(.975);v=p
 for _ in range(80):
  q=(v+e)/2
  if n*(q-p)**2>z*z*q*(1-q):e=q
  else:v=q
 return q
for r in csv.DictReader(open('comparisons.csv')):
 a,n,b,m=[int(r[j]) for j in ('x','n','y','m')]
 for s in [0,1]:
  w=((edge(a,n,s)-a/n)**2+(edge(b,m,1-s)-b/m)**2)**.5
  assert abs(float(r[['lower95','upper95'][s]])-(a/n-b/m+(2*s-1)*w))<1e-10
for r in csv.DictReader(open('zero_scenarios.csv')):
 u=float(r['scenario_upper_per_1000'])/1000
 if u<1:assert abs((1-u*float(r['assumed_detection']))**int(r['legacy_n'])-.05)<1e-10
print('Reproduction, score inversion and zero-event checks passed.')
# Enumerate all missed-visit joint tables without assuming independence.
def read(f):
 with open(f) as h:return list(csv.DictReader(h))
obs=read('overlap.csv')
feasible=[]
for both in range(186):
 only6,only12=24-both,29-both
 neither=185-both-only6-only12
 if min(only6,only12,neither)<0:continue
 k=185-neither
 feasible.append((both,k,int((21+k)*183>=66*185)))
assert feasible==[(int(r['miss_both']),int(r['miss_any']),int(r['could_erase'])) for r in obs]
assert [a for a,b,c in feasible if c]==list(range(8))
assert 50*183<66*185 and 66*183<66*185<=67*183
for row,(l,u) in zip(read('bounds.csv'),[(29,26),(53,45),(164,117)],strict=True):
 assert abs(float(row['lower_pp'])-100*(66/183-(21+l)/185))<1e-8
 assert abs(float(row['upper_pp'])-100*((66+u)/183-21/185))<1e-8
assert len(read('fixed_results.csv'))==8
assert {r['lead'] for r in read('fixed_results.csv') if float(r['chance_at_001'])>=.8}=={'Huang'}
print('All attendance tables, bounds and fixed-frame checks passed.')
