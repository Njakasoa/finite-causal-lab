"""Independent rational audit of all affine phase tables.

No constructor import. RREF recomputes the solvability locus; testing a
parameter point alone would not establish this affine identity.
"""
from fractions import Fraction as Q
from pathlib import Path
import copy,json,signal,sys


def rank(rows):
    a=[list(map(Q,row)) for row in rows]
    if not a:return 0
    k=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[k],a[pivot]=a[pivot],a[k];v=a[k][j];a[k]=[x/v for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k


def audit(table):
    rows=table['phases'];assert len(rows)==120
    keys=set();counts={'rank5':0,'rank6':0,'kernel1':0,'affine_identity_rows':0}
    rhs=[[2,0,0,0,0],[1,0,0,0,0],[0,2,0,0,0],[0,0,0,0,2],[0,0,0,1,0],[0,0,4,0,0]]
    for row in rows:
        motif,order,tri,phase=(row[k] for k in ('motif','ordering','triangle','phase'))
        assert motif in ('1000','1110') and order in ('A<B','A>B') and tri in ('low','high') and -1<=phase<=13
        key=(motif,order,tri,phase);assert key not in keys;keys.add(key)
        # Exact representative verifies the stored support labels. Analytic
        # threshold ordering for every A,B in the chamber is TP39.3.
        A,B=(Q(1,3),Q(2,3)) if order=='A<B' else (Q(2,3),Q(1,3))
        Y=1-A*B if motif=='1000' else (1-A)*(1-B)
        thresholds={'zero':Q(0),'twoA':2*A,'A':A,'p00':A*Y,'p10':A*(Y+A),'p01':A*(Y+B),'p11':A*(Y+A+B)}
        events=sorted(thresholds,key=thresholds.get);assert row['events']==events
        values=[thresholds[k] for k in events]
        price=values[0]-1 if phase==-1 else values[-1]+1 if phase==13 else values[phase//2] if phase%2==0 else (values[phase//2]+values[phase//2+1])/2
        pairs=[(0,0),(1,0),(0,1)] if tri=='low' else [(1,0),(0,1),(1,1)]
        expected=[]
        for J,K in pairs:
            costs=[I*(A*(J+K)-price) for I in (0,1)]
            expected.extend(('cube',(I,J,K)) for I in (0,1) if costs[I]==min(costs))
        for L in (0,1):
            costs=[A*A*(n==2)+A*Y*n+A*B*n*L-price*n for n in (0,1,2)]
            expected.extend(('line',(n,L)) for n in (0,1,2) if costs[n]==min(costs))
        cells=[(c['kind'],tuple(c['indices'])) for c in row['cells']]
        assert sorted(cells)==sorted(expected) and len(set(cells))==len(cells)
        cols=[]
        for kind,indices in cells:
            if kind=='cube':I,J,K=indices;cols.append([1,0,J,K,0,I])
            else:n,L=indices;cols.append([0,1,0,0,L,n])
        mat=[list(x) for x in zip(*cols)];n=len(cells);r=rank(mat);assert r==row['rank']
        particular=[list(map(Q,x)) for x in row['particular']];kernel=[list(map(Q,x)) for x in row['kernel']];residual=[list(map(Q,x)) for x in row['consistency']]
        assert len(particular)==n and all(len(x)==5 for x in particular)
        assert all(len(x)==n for x in kernel) and len(kernel)==n-r and rank(kernel)==len(kernel)
        assert all(sum(a*b for a,b in zip(m,k))==0 for m in mat for k in kernel)
        # Differences AP-R must lie in the announced consistency ideal.
        assert all(len(x)==5 for x in residual)
        rr=rank(residual);assert rr==6-r
        differences=[[sum(mat[i][j]*particular[j][k] for j in range(n))-rhs[i][k] for k in range(5)] for i in range(6)]
        assert rank(residual+differences)==rr
        # Each announced equation must really be implied by Ax=Rz.
        joint=[mat[i]+[-Q(x) for x in rhs[i]] for i in range(6)]
        assert rank(joint+[[Q(0)]*n+x for x in residual])==rank(joint)
        counts['rank'+str(r)]+=1;counts['kernel1']+=len(kernel)==1;counts['affine_identity_rows']+=6
    # Every support contained in the cube-event support inherits a support
    # obstruction; it need not possess the same dual price. This is a set
    # inclusion check, separate from the analytic stationarity argument.
    included=[]
    for motif in ('1000','1110'):
        for order in ('A<B','A>B'):
            for tri in ('low','high'):
                group=[r for r in rows if (r['motif'],r['ordering'],r['triangle'])==(motif,order,tri)]
                event=next(r for r in group if r['phase']==2*r['events'].index('A'))
                support={(c['kind'],tuple(c['indices'])) for c in event['cells']}
                phases=[r['phase'] for r in group if {(c['kind'],tuple(c['indices'])) for c in r['cells']}<=support]
                assert phases==[event['phase']-1,event['phase'],event['phase']+1]
                included.extend((motif,order,tri,k) for k in phases)
    counts['cube_event_contained_phases']=len(included)
    return counts


def main():
    source=Path(sys.argv[1]);out=Path(sys.argv[2]);doc=json.loads(source.read_text());counts=audit(doc);mutations=[]
    def reject(name,mutator):
        changed=copy.deepcopy(doc);mutator(changed)
        try:audit(changed)
        except (AssertionError,ValueError,IndexError,KeyError):mutations.append(name);return
        raise AssertionError('mutation survived: '+name)
    reject('duplicate_phase',lambda d:d['phases'].__setitem__(1,copy.deepcopy(d['phases'][0])))
    reject('wrong_rank',lambda d:d['phases'][0].__setitem__('rank',6))
    reject('wrong_support',lambda d:d['phases'][0]['cells'][0]['indices'].__setitem__(0,1))
    reject('wrong_event_order',lambda d:d['phases'][0]['events'].reverse())
    i=next(i for i,r in enumerate(doc['phases']) if r['rank']==6)
    reject('affine_mass_coefficient',lambda d:d['phases'][i]['particular'][0].__setitem__(0,str(Q(d['phases'][i]['particular'][0][0])+1)))
    j=next(i for i,r in enumerate(doc['phases']) if r['kernel'])
    reject('kernel_coefficient',lambda d:d['phases'][j]['kernel'][0].__setitem__(0,str(Q(d['phases'][j]['kernel'][0][0])+1)))
    k=next(i for i,r in enumerate(doc['phases']) if r['consistency'])
    reject('false_consistency_equation',lambda d:d['phases'][k]['consistency'][0].__setitem__(0,str(Q(d['phases'][k]['consistency'][0][0])+1)))
    result={'status':'PASS','scope':'universal affine margin identities; representative support audit supplemented by analytic threshold ordering TP39.3; no energetic exclusion',**counts,'mutations_rejected':mutations}
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':signal.alarm(470);main()
