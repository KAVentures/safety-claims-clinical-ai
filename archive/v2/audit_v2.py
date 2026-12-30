"""Run beside the original CSVs after analyse.py. Python 3, standard library."""
import csv,math
from collections import Counter
def read(name):return list(csv.DictReader(open(name+'.csv',encoding='utf8')))
C=read('out_claims'); A=read('out_frame_a'); L=read('out_large_trials')
assert len(C)==22 and len(A)==50 and len(L)==29
assert len({r['ref'] for r in A})==50
print(Counter(r['kind'] for r in C))
def upper(n):return -1000*math.expm1(math.log(.05)/n)
notes={
'Dean':'Hypothetical zero. Extract actual readmission and mortality results by setting.',
'Pavel':'Hypothetical zero. Use reported inappropriate medication comparison among neonates with seizures separately.',
'MASAI':'2023 quote uses screen detection. Separate 2026 interval cancer analysis.',
'CONCERN':'Encounters, not unique patients. Verify reporting mechanism, clustering and repeat visits.',
'Oesophageal':'Tandem AI-first vs routine-first. Verify safety follow-up for both sequences.',
'Walker':'74 accepted recommendations. Three minor bleeds. Do not extrapolate major bleeding bound.',
'PULsE-AI':'Attendees are one selected stage. Specify harm opportunity before denominator.',
'COLO-DETECT':'Device attribution differs from all serious events. Verify events vs people.',
'Agweyu':'Cluster randomisation. Obtain adjusted endpoint estimate and missing outcome counts.',
'GOLDEN':'Keep adjusted HR scale. Do not treat HR conversion as a risk difference CI.',
'Mathioudakis':'Separate attribution from incidence. Check adverse event supplement.',
'Seol':'Keep death or confidentiality limitation in endpoint label.',
'Nayak':'Restrict to clinician intervention criterion.',
'Li Y':'Clarify meaning of significant.',
'Sadeh':'Clarify additional events and attribution.',
'MADLAD':'Retrieve antecedent and definition of incidents.',
'Carrasco':'Drug reactions only. Verify people vs events.',
'Nimri':'Severe diabetes events only. Preserve comparator.',
'Gong':'Obtain full monitoring protocol.',
'Li G':'Exercise-specific events. Check losses.',
'Jayakumar':'Verify active vs spontaneous collection.',
'Shimabukuro':'Check collection procedure and window.'}
with open('claim_review.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['study','v2_kind','method_code','v2_upper_per_1000','hypothetical_zero','detection_fraction_needed_at_1_per_1000_if_zero','review_task'])
 for r in C:
    s=r['study'];z=r['kind']=='zero';n=int(r['n1'])
    if z:assert round(upper(n),2)==float(r['largest_excess_not_excluded_per_1000'])
    w.writerow([s,r['kind'],r['harm_method'],r['largest_excess_not_excluded_per_1000'],'assumes zero' in r['basis'],upper(n) if z else '',next(v for k,v in notes.items() if s.startswith(k))])
for name,rows in [('all',C),('A/B',[r for r in C if r['frame']!='C']),('C',[r for r in C if r['frame']=='C']),('compare',[r for r in C if r['kind']=='compare']),('zero',[r for r in C if r['kind']=='zero'])]:
 print(name,len(rows),'below 1 and 10 per 1000 respectively',*[sum(int(r['excludes_1_in_'+t]) for r in rows) for t in ['1000','100']])
for r in C:
 if r['kind']=='zero' and upper(int(r['n1']))<1: print(r['study'],'minimum ascertainment fraction',upper(int(r['n1'])))
print('Frame A full',Counter(r['harm_method'] for r in A if r['read']=='full'))
for r in A:
 if r['lead']=='Manz':print('Manz A',r['ai_arm'])
for r in L:
 if r['trial'].startswith('Manz'):print('Manz large',r['ai_arm'])
print('Large studies crossing 8764 with contact count')
for r in L:
 if int(r['contact'] or 0)>=8764: print(r['trial'],r['contact_label'])
