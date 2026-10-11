"""Exact affine feasibility of y,z,w windows at fixed nu; bounded diagnostic."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from stationarity import parameters,reduction,matrix

def add(*rows):return [sum(row[j] for row in rows) for j in (0,1)]
def mul(row,c):return [v*c for v in row]
def const(c):return [c,F(0)]
def val(row,t):return row[0]+row[1]*t

def encode(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [encode(v) for v in x]
    return x

def solve(record,nu):
    pars=parameters(*record['profile']);doc=reduction(pars,'1000','A<B',record['triangle'],6);M,b,_=matrix(pars,'1000',doc['soft'])
    psi=[[row[0]+row[1]+nu*row[3]+row[4],row[2]-nu*row[1]] for row in M]
    beta=b[2]-nu*b[1];assert beta>0
    V=add(psi[2],mul(psi[1],-nu));theta=add(mul(psi[1],b[2]),mul(psi[2],-b[1]));eta=add(mul(V,b[4]),mul(psi[4],-beta),mul(theta,-1))
    den=pars['t1']*beta;assert den>0
    rho,als,rhs,alpha=(pars[k] for k in ('rho','alpha_s','rho_s','alpha'));v0=4*alpha-(2-2*rho-2*als)+rhs-1
    masses=[add(const((2-2*rho-2*als)*den),theta),add(const(2*rho*den),mul(theta,-1)),add(const(2*als*den),mul(theta,-1)),theta,add(const((1-rhs)*den),mul(eta,-1)),eta,add(const((rhs-v0)*den),theta,eta),add(const(v0*den),mul(theta,-1),mul(eta,-1))]
    c=2*pars['l']-pars['r'];h=2*pars['r']-pars['l'];a=c/(3*pars['l']);q=h/(3*pars['r'])
    inequalities={f'hard_mass_{i}':row for i,row in enumerate(masses)}
    inequalities.update(X_half=add(V,const(-2*beta)),ST_u=add(mul([nu+a,1-a],2*beta),mul(V,-1)),ST_w=add(mul([2-q,q],2*beta),mul(V,-1)))
    lower,upper=F(0),nu;lo_name,hi_name='lambda>0','lambda<nu';impossible=None
    for name,(a0,a1) in inequalities.items():
        if a1>0 and -a0/a1>lower:lower=-a0/a1;lo_name=name
        elif a1<0 and -a0/a1<upper:upper=-a0/a1;hi_name=name
        elif not a1 and a0<0:impossible=name
    feasible=not impossible and lower<=upper and upper>0 and lower<nu
    result=dict(nu=nu,feasible=feasible,lambda_interval=[lower,upper],lower_active=lo_name,upper_active=hi_name,constant_obstruction=impossible)
    if feasible:
        lam=(lower+upper)/2;assert 0<lam<nu
        X=beta/val(V,lam);th=val(theta,lam)/den;et=val(eta,lam)/den
        v=[X,X*(1-lam*nu),lam*X,nu*X,X]
        actual,linear,cells=matrix(pars,'1000',doc['soft'],th,et)
        residual=[sum(row[j]*v[j] for j in range(5))-linear[i] for i,row in enumerate(actual)]
        assert all(val(row,lam)>=0 for row in inequalities.values())
        assert residual[1]==residual[2]==residual[4]==0
        assert min(cell['weight'] for cell in cells)>=0
        result.update(lambda_value=lam,X=X,theta=th,eta=et,residual=residual,all_stationarity_rows_zero=not any(residual))
    return result

def main():
    signal.alarm(530);start=time.monotonic()
    profiles=json.loads((ROOT/'experiments/round44/candidate_diagnostic.json').read_text())['records'];records=[]
    for row in profiles:
        record=dict(profile=row['profile'],triangle=row['triangle'],IG_class=row['IG_class'],probes=[solve(row,nu) for nu in (F(1,2),F(2,3),F(3,4))]);records.append(record)
        print(json.dumps(encode(dict(profile=row['profile'],triangle=row['triangle'],feasible_nu=[r['nu'] for r in record['probes'] if r['feasible']]))),flush=True)
    result=dict(scope='Sixteen fixed realized IG profiles from44, three fixed nu values each; exact affine lambda feasibility of masses/amplitudes/ST and rows y,z,w. Remaining rows explicitly audited; no universal claim.',records=records,feasible_windows=sum(p['feasible'] for r in records for p in r['probes']),elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_suffix('.json').write_text(json.dumps(encode(result),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
