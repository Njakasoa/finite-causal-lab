"""Exact independent pair-energy reconstruction versus frozen reduction39."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from line_symbolic import full_model
from polynomial_exact import evaluate
from symbolic_reduction import cleared,inverse_reduction
from stationarity import parameters,reduction,full_candidate


def check(s,triangle,ordering,event):
    start=time.monotonic();doc=full_model(s,triangle,ordering,event)
    old=inverse_reduction(cleared('1000',ordering,triangle,doc['phase'],s))
    for key in ('K','d','D','NX','NU','N','critical'):assert doc[key]==old[key],key
    rows=[]
    for l,r,a,b in ((3,4,1,3),(1000,1000,2,999),(15,25,2,23)):
        for lam in (F(1,3),F(3,8),F(7,8)):
            point=(F(a,l),F(b,r),F(1,l),F(1,r),lam)
            scalar=reduction(parameters(l,r,a,b,s),'1000',ordering,triangle,doc['phase'])
            candidate=full_candidate(scalar,lam)
            theta=evaluate(doc['theta_num'],point)/evaluate(doc['theta_den'],point)
            eta=evaluate(doc['eta_num'],point)/evaluate(doc['eta_den'],point)
            assert theta==candidate['theta'] and eta==candidate['eta']
            masses=[evaluate(p,point)/evaluate(doc['hard_mass_den'],point) for p in doc['hard_mass_nums']]
            t1=scalar['parameters']['t1']
            assert masses==[cell['weight']/t1 for cell in candidate['cells'][:8]]
            rows.append({'profile':[l,r,a,b,s],'lambda':lam,'theta':theta,'eta':eta,'hard_masses':masses})
    return {'s':s,'triangle':triangle,'ordering':ordering,'event':event,'phase':doc['phase'],'identities':7,
            'rational_reconstructions':rows,'mass_degrees':[max(sum(k[:4]) for k in p) if p else 0 for p in doc['hard_mass_nums']],
            'mass_lambda_degrees':[max(k[4] for k in p) if p else 0 for p in doc['hard_mass_nums']],
            'elapsed_seconds':time.monotonic()-start,'status':'PASS'}


def main():
    signal.alarm(570);p=argparse.ArgumentParser();p.add_argument('--all',action='store_true');p.add_argument('--report',type=Path);args=p.parse_args();start=time.monotonic()
    cases=[(s,t,o,e) for s in (-1,1) for t in ('low','high') for o in ('A<B','A>B') for e in ('p01','p10')] if args.all else [(-1,'low','A>B','p10')]
    rows=[check(*case) for case in cases];result={'status':'PASS','cases':rows,'elapsed_seconds':time.monotonic()-start}
    out=args.report or Path(__file__).with_name('model_verification'+('_all' if args.all else '')+'.json')
    out.write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'PASS','case_count':len(rows),'identities':sum(r['identities'] for r in rows),'rational_reconstructions':sum(len(r['rational_reconstructions']) for r in rows),'elapsed_seconds':result['elapsed_seconds']},sort_keys=True))

if __name__=='__main__':main()
