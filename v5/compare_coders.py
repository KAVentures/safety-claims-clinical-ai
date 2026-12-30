"""Agreement between our coding and the second AI coder. Run in this folder."""
import csv,math
from collections import Counter
T={r['pmcid']:r for r in csv.DictReader(open('trials.csv'))};S={r['pmcid']:r for r in csv.DictReader(open('second_coder.csv')) if r['pmcid'] in T}
assert set(S)==set(T);z=1.959964
def kap(a,b):
    n=len(a);k=sum(x==y for x,y in zip(a,b));A,B=Counter(a),Counter(b);pe=sum(A[v]*B[v] for v in A)/n/n;return f'{k}/{n} ({100*k/n:.0f}%), kappa {(k/n-pe)/(1-pe):.2f}'
for t,ids in [('all trials',list(T)),('random rows 1-60',[i for i in T if int(S[i]['form_row'])<=60])]:
    print(t);print('  method clear or not:',kap([T[i]['methods']=='yes' for i in ids],[S[i]['methods']=='yes' for i in ids]))
    for k in('methods','by_arm','reassuring'): print(' ',k+':',kap([T[i][k] for i in ids],[S[i][k] for i in ids]))
Q={r['pmcid']:r for r in csv.DictReader(open('second_coder_draft.csv')) if r['pmcid'] in T}
print('first draft of the second coding, before it was revised')
print('  method clear or not:',kap([T[i]['methods']=='yes' for i in T],[Q[i]['methods']=='yes' for i in T]))
for k in('by_arm','reassuring'): print(' ',k+':',kap([T[i][k] for i in T],[Q[i][k] for i in T]))
def w(x,n):
    p=x/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return p,c-h,c+h
print('comparison using the second coder alone')
for n,f in [('method clear',lambda r:r['methods']=='yes'),('results by group',lambda r:r['by_arm']=='yes'),('reassuring',lambda r:r['reassuring']=='yes')]:
    A=[f(S[i]) for i in T if T[i]['group']=='AI'];C=[f(S[i]) for i in T if T[i]['group']!='AI'];p,l,u=w(sum(A),len(A));q,L,U=w(sum(C),len(C));d=p-q
    print(f'  {n}: AI {sum(A)}/{len(A)} ({100*p:.0f}%), non-AI {sum(C)}/{len(C)} ({100*q:.0f}%), diff {100*d:.1f} ({100*(d-math.hypot(p-l,U-q)):.1f} to {100*(d+math.hypot(u-p,q-L)):.1f})')
R=[i for i in T if S[i]['reassuring']=='yes'];print('  reassuring',len(R),'without clear method',sum(S[i]['methods']!='yes' for i in R))
print('first coding, only AI trials the second coder also called AI')
for n,f in [('method clear',lambda r:r['methods']=='yes'),('reassuring',lambda r:r['reassuring']=='yes')]:
    A=[f(T[i]) for i in T if T[i]['group']=='AI' and S[i]['uses_ai']=='yes'];C=[f(T[i]) for i in T if T[i]['group']!='AI'];p,l,u=w(sum(A),len(A));q,L,U=w(sum(C),len(C));d=p-q
    print(f'  {n}: AI {sum(A)}/{len(A)} ({100*p:.0f}%), non-AI {sum(C)}/{len(C)} ({100*q:.0f}%), diff {100*d:.1f} ({100*(d-math.hypot(p-l,U-q)):.1f} to {100*(d+math.hypot(u-p,q-L)):.1f})')
