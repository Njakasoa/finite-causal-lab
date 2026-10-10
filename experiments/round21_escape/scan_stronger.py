"""Search minimal rounded IG profiles on their true minimum-variance face."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round19.explore_attainment import profiles,frac,phase_one
from experiments.round21_escape.search import instance,run_case
from experiments.round21_escape.scan_actual import variance_face


def main(args):
    start=time.monotonic();cases=0;obstructions=0;empty_AC=0
    with args.output.open('x') as out:
        for T in range(args.min_T,args.max_T+1):
            for m in range(args.min_m,args.max_m+1):
                for r in range(1,m//2+1):
                    k=T*r//m;h=T*r-k*m;l=m-r;seen=set()
                    for q in range(lcm(T*l,T*r)):
                        a=(m-h)*q+r*(k+1-T)
                        fL,fH=frac(F((T-k)*a,T*l)),frac(F(k*a,T*r))
                        if (fL,fH) in seen or fL==fH==0:continue
                        seen.add((fL,fH))
                        for groups in profiles(m,T,r,fL,fH):
                            doc=instance(m,T,r,q,groups);cases+=1
                            info={k:doc[k] for k in ('m','T','r','q','N','D','groups')};info['orbits']=len(doc['orbits'])
                            if len(doc['orbits'])>args.orbit_limit:
                                info['status']='skipped_orbit_limit';out.write(json.dumps(info,default=str,sort_keys=True)+'\n');out.flush();continue
                            ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
                            A=[[row[i] for i in ids] for row in doc['A']];b=doc['b'][:]
                            feasibility=phase_one(A,b) if ids else dict(feasible=False)
                            eligible=False;minimum_variance=doc['D']
                            if not feasibility['feasible']:
                                empty_AC+=1;info['status']='AC_unattainable';vf=variance_face(doc)
                                info['variance_face']=vf;ids=vf['ids'];minimum_variance=vf['variance'];eligible=True
                            else:
                                for c in range(len(doc['K'])):
                                    A.append([doc['orbits'][i]['sum']*doc['orbits'][i]['counts'][c] for i in ids])
                                    b.append(doc['D']/doc['N']*doc['delta'][c]*doc['K'][c])
                                joint=phase_one(A,b)
                                if joint['feasible']:info['status']='scalar_attainment'
                                else:info['status']='eigen_obstructed';info['eigen_dual']=joint;eligible=True
                            if eligible:
                                obstructions+=1
                                print(json.dumps(dict(obstruction=[m,T,r,q],status=info['status'],cases=cases,obstructions=obstructions,elapsed=time.monotonic()-start)),flush=True)
                                try:
                                    opt=run_case(doc,args.iterations,ids,minimum_variance);info['optimization']=opt
                                    excess=-opt['global_derivative']-opt['face']['gap']
                                    print(json.dumps(dict(parameters=[m,T,r,q],separation=opt['separation'],strict_gap=opt['strict_gap'],outward_excess=excess,face_gap=opt['face']['gap'],elapsed=time.monotonic()-start),default=str),flush=True)
                                except (ValueError,AssertionError,ArithmeticError) as exc:info['optimization_error']=repr(exc)
                            info['elapsed_seconds']=time.monotonic()-start;out.write(json.dumps(info,default=str,sort_keys=True)+'\n');out.flush()
                            if info.get('optimization',{}).get('separation'):
                                print(json.dumps(dict(found=True,cases=cases,obstructions=obstructions,empty_AC=empty_AC,seconds=time.monotonic()-start)),flush=True);return
                        if time.monotonic()-start>570:
                            print(json.dumps(dict(stopped='time_budget',cases=cases,obstructions=obstructions,empty_AC=empty_AC,seconds=time.monotonic()-start)),flush=True);return
        print(json.dumps(dict(found=False,cases=cases,obstructions=obstructions,empty_AC=empty_AC,seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--min-m',type=int,default=6);p.add_argument('--max-m',type=int,default=8);p.add_argument('--min-T',type=int,default=4);p.add_argument('--max-T',type=int,default=5);p.add_argument('--orbit-limit',type=int,default=350);p.add_argument('--iterations',type=int,default=80);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590);main(args)
