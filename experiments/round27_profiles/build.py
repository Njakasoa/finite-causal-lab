"""Three selected strict IG classes: exact exclusion of nonminimal norms.

One computation process, 470-second alarm, standard-library Fraction only.
No search over kernels: phase I tests arithmetic-variance equality; a failed
test is retained and followed by at most four explicit rational mixtures.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import lcm
from pathlib import Path
import argparse, hashlib, json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round19.explore_attainment import phase_one
from experiments.round21_escape.search import instance,energy
from experiments.round21_escape.build_profiles import coefficients,construct_profile,threshold,expand


def groups_for(m,r,fL,fH,counts):
    low=m-r;K=int(low*fL+r*fH)
    groups=[]
    for a,n in sorted(Counter(counts).items()):
        b=K-a
        assert 0<=a<=r and 0<=b<=low
        cats=[(low-b,-fL,0),(b,1-fL,0),(r-a,-fH,1),(a,1-fH,1)]
        groups.append((n,a,[cat for cat in cats if cat[0]]))
    return groups


def arithmetic_test(doc):
    N,D=doc['N'],doc['D']
    ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
    A=[[line[i] for i in ids] for line in doc['A']]
    b=doc['b'][:]
    for z in range(len(doc['K'])):
        A.append([doc['orbits'][i]['sum']*doc['orbits'][i]['counts'][z] for i in ids])
        b.append(D/N*doc['K'][z]*doc['delta'][z])
    joint=phase_one(A,b)
    certificate=dict(instance=doc,joint_A=A,joint_b=b,face_ids=ids,joint=joint)
    if joint['feasible']:
        full=[F(0)]*len(doc['orbits'])
        for i,x in zip(ids,joint['weights']):full[i]=F(x)
        value,potential,_=energy(doc,full,True)
        assert value==N*N/(doc['T']*N-D)
        potential=[d/(doc['T']-D/N) for d in doc['delta']]
        certificate.update(weights=full,E=value,potential=potential)
    return certificate


def main(destination):
    started=time.monotonic()
    selected=[
        ('dense_m14',14,3,5,31,(2,3,3)),
        ('vo_clone_m15',15,3,6,4,(2,2,2)),
        ('bp_clone_m33',33,3,12,29,(10,10,10)),
    ]
    rows=[]
    for name,m,T,r,s,counts in selected:
        low,k,h,u,v,period=coefficients(m,T,r)
        fL=(u[0]*s+v[0])%1;fH=(u[-1]*s+v[-1])%1
        groups=groups_for(m,r,fL,fH,counts)
        doc=instance(m,T,r,s,groups)
        N,D=doc['N'],doc['D']
        assert fL!=fH and N>0
        canonical=arithmetic_test(doc)
        ids,A,b,joint=(canonical[key] for key in ('face_ids','joint_A','joint_b','joint'))
        face_margins=None
        witnesses=[]
        if joint['feasible']:
            full=[F(0)]*len(doc['orbits'])
            for i,x in zip(ids,joint['weights']):full[i]=F(x)
            value=canonical['E'];hpot=canonical['potential']
            assert value==N*N/(T*N-D)
            witnesses.append(dict(kind='arithmetic_scalar_attainer',weights=full,
                                  E=value,potential=hpot))
        else:
            face_margins=phase_one(A[:len(doc['A'])],b[:len(doc['b'])])
            if face_margins['feasible']:
                full=[F(0)]*len(doc['orbits'])
                for i,x in zip(ids,face_margins['weights']):full[i]=F(x)
                for step in (F(0),F(1,100),F(1,10),F(1,2)):
                    weights=[(1-step)*x+step*y for x,y in zip(full,doc['uniform'])]
                    try:
                        value,hpot,cost=energy(doc,weights,True)
                    except ValueError:
                        witnesses.append(dict(kind='explicit_mixture',step=step,error='delta outside image'))
                        continue
                    witnesses.append(dict(kind='explicit_mixture',step=step,weights=weights,
                                          E=value,potential=hpot))
        p=F(r,m);beta=F(h,m);sigma=p*(1-p)
        alpha=(beta*(1-beta)/(T*sigma)-1)/(T-1)
        eta=(r*fH)%1
        W=F(m*T,low*r)*eta*(1-eta)
        E0=(N-W)/(T-1)+W/(T-1+alpha)
        lower=(N+2)**2/(T*(N+2)-D)
        best=min((w for w in witnesses if 'E' in w),key=lambda w:w['E'],default=None)
        delta=expand(groups);Q=threshold(m,T,r,delta)
        q=s+period*max(0,-((s-Q)//period))
        c=T*sigma/(T*T*sigma-beta*(1-beta))
        row=dict(name=name,instance=doc,fL=fL,fH=fH,period=period,high_counts=counts,
                 joint_A=A,joint_b=b,face_ids=ids,joint=joint,face_margins=face_margins,
                 witnesses=witnesses,best=best,alpha=alpha,W=W,E0=E0,
                 nonminimal_lower=lower,nonminimal_excluded=best is not None and best['E']<lower,
                 c=c,threshold=Q,delta=delta,
                 realizations=[construct_profile(m,T,r,qq,delta) for qq in (q,q+period)])
        K=int(low*fL+r*fH)
        profile_counts=[candidate for candidate in combinations_with_replacement(
            range(max(0,K-low),min(r,K)+1),T) if sum(candidate)==T*r*fH]
        alternatives=[]
        # Same selected class, all its minimal profiles. No additional class
        # or continuous optimization is introduced by this exact enumeration.
        for candidate in profile_counts:
            if candidate==counts:
                continue
            alternative=instance(m,T,r,s,groups_for(m,r,fL,fH,candidate))
            test=arithmetic_test(alternative)
            test['high_counts']=candidate
            alternatives.append(test)
        row.update(minimal_profiles=profile_counts,alternatives=alternatives)
        rows.append(row)
        print(json.dumps(dict(name=name,N0=str(N),D=str(D),joint=joint['feasible'],
                              E0=str(E0),best=str(best['E']) if best else None,
                              nonminimal_lower=str(lower),excluded=row['nonminimal_excluded'],
                              orbits=len(doc['orbits']),minimal_profiles=len(profile_counts),
                              scalar_alternatives=sum(t['joint']['feasible'] for t in alternatives),
                              seconds=time.monotonic()-started)),flush=True)
    dependencies=['experiments/round19/explore_attainment.py','experiments/round19/analyze_obstruction.py',
                  'experiments/round21_escape/search.py','experiments/round21_escape/build_profiles.py',
                  'proofs/integer_gap_limit.md','proofs/variance_escape.md','proofs/block_profile_reduction.md',
                  'proofs/uniform_profile_radius.md','proofs/balanced_profile_obstruction.md',
                  'proofs/equal_fraction_obstruction.md']
    data=dict(kind='global_minimal_selected_v1',cases=rows,
              source_sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in dependencies})
    destination.write_text(json.dumps(data,default=str,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('output',type=Path);args=parser.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('470seconds')))
    signal.alarm(470)
    main(args.output)
