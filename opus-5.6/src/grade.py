"""small palette corrections in the last pass: painted colour > change, per part of a shot (table: grade_tab.py), blended between the parts"""
import numpy as np
from grade_tab import GRADE
CUTS=[0,40,76,113,149,185,209,233,257,305,353,401,437,497]; SG=9./255
K=sorted(GRADE); END={k:(K+[497])[i+1]-1 for i,k in enumerate(K)}
def _tab(k): return [([float(v)/255 for v in q.split('>')[0].split(',')],[float(v)/255 for v in q.split('>')[1].split(',')]) for q in GRADE[k].split()]
def parts(f):
    """the two tables of frame f and how much of the second"""
    k=max(q for q in K if q<=f); s=max(c for c in CUTS if c<=f); mid=lambda q:(q+END[q])/2; same=lambda q:s<=q<min(c for c in CUTS if c>f)
    i=K.index(k); j=i+1 if f>=mid(k) else i-1
    if not(0<=j<len(K) and same(K[j])): return k,k,0.
    a,b=mid(k),mid(K[j]); return k,K[j],float((f-a)/(b-a))
def set_grade(t,f):
    t=t.copy(); a,b,u=parts(f)
    for r,k in ((26,a),(28,b)):
        for i,(c,d) in enumerate(_tab(k)[:t.shape[1]]): t[r,i]=c+[1/(2*SG*SG)]; t[r+1,i]=d+[0]
    t[30,0]=[1-u,u,0,0]; return t
