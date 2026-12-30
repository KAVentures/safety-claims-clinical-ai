import csv,math,statistics
from pathlib import Path
import subprocess,sys
names=['comparisons.csv','zero_scenarios.csv','ledger.csv','frame_flags.csv','large_flags.csv','reader_form.csv']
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
for r in csv.DictReader(open(names[0])):
 a,n,b,m=[int(r[j]) for j in ('x','n','y','m')]
 for s in [0,1]:
  w=((edge(a,n,s)-a/n)**2+(edge(b,m,1-s)-b/m)**2)**.5
  assert abs(float(r[['lower95','upper95'][s]])-(a/n-b/m+(2*s-1)*w))<1e-10
for r in csv.DictReader(open(names[1])):
 u=float(r['scenario_upper_per_1000'])/1000
 if u<1:assert abs((1-u*float(r['assumed_detection']))**int(r['legacy_n'])-.05)<1e-10
print('Reproduction, score inversion and zero-event checks passed.')
