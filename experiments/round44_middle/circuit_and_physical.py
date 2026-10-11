"""Exact soft-line circuit identity and twelve motivated projected points."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled, times, variable, evaluate
from certificate_tools import polynomial_digest, digest


def sign(x):return (x>0)-(x<0)


def main():
    signal.alarm(520);start=time.monotonic()
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
             if d.get('event')=='p10' and d.get('ordering')=='A<B']
    rows=[]
    for domain in domains:
        s,triangle=domain['s'],domain['triangle']
        new=full_model(s,triangle,'A<B','p10')
        old=full_model(s,triangle,'A>B','p01')
        lam,p,q=variable(4),variable(2),variable(3)
        omega=new['soft_weights'][4]
        assert omega==old['soft_weights'][5]
        k=scaled(times(plus(p,q),plus(scaled(p,2),scaled(q,-1)),omega),3)
        delta=[scaled(times(k,lam,lam),-2),times(k,lam),{}]
        identities=[]
        for name,lhs,rhs in [
            ('K00',new['K'][0][0],plus(old['K'][0][0],delta[0])),
            ('K01',new['K'][0][1],plus(old['K'][0][1],delta[1])),
            ('K11',new['K'][1][1],old['K'][1][1]),
            ('d0',new['d'][0],old['d'][0]),('d1',new['d'][1],old['d'][1]),
            ('NX',new['NX'],plus(old['NX'],scaled(times(k,lam,new['d'][1]),-1))),
            ('NU',new['NU'],plus(old['NU'],scaled(times(k,lam,plus(new['d'][0],scaled(times(lam,new['d'][1]),2))),-1))),
            ('J',plus(new['NU'],scaled(times(lam,new['NX']),-1)),
                   plus(old['NU'],scaled(times(lam,old['NX']),-1),
                        scaled(times(k,lam,plus(new['d'][0],times(lam,new['d'][1]))),-1))),
        ]:
            assert lhs==rhs,name
            identities.append(name)
        vertices=[tuple(map(F,v)) for v in domain['vertices']]
        center=tuple(sum(v[i] for v in vertices)/len(vertices) for i in range(4))
        alpha,rho,pv,qv=center
        assert pv>0 and qv>0 and 2*pv>qv and 2*qv>pv
        probes=[]
        for value in (F(1,4),F(1,2),F(3,4)):
            point=center+(value,)
            D,NX,NU,C=[evaluate(new[key],point) for key in ('D','NX','NU','critical')]
            assert D>0
            X,U=3*(pv+qv)*NX/D,3*(pv+qv)*NU/D
            nu=NU/NX if NX else None
            den=evaluate(new['hard_mass_den'],point)
            masses=[evaluate(poly,point)/den for poly in new['hard_mass_nums']] if den else []
            theta=evaluate(new['theta_num'],point)/den if den else None
            eta=evaluate(new['eta_num'],point)/den if den else None
            stu=U-F(1,2)+value*X+(2*qv-pv)*(1-value)*X/(3*qv)
            stw=2*X-F(1,2)-(2*pv-qv)*(1-value)*X/(3*pv)
            probes.append({'lambda':str(value),'X':str(X),'U':str(U),'nu':str(nu),
                           'C_sign':sign(C),'G_sign':sign(NU-NX),'J_sign':sign(NU-value*NX),
                           'MC_sign':sign(F(1,2)-X),'STu_sign':sign(stu),'STw_sign':sign(stw),
                           'theta':str(theta),'eta':str(eta),
                           'hard_mass_signs':[sign(mass) for mass in masses],
                           'hard_masses':[str(mass) for mass in masses],
                           'projected_dominance':X>0 and nu is not None and value<nu<1})
        row={'s':s,'triangle':triangle,'domain_digest':digest(domain),'identity_names':identities,
             'omega_digest':polynomial_digest(omega),'k_digest':polynomial_digest(k),
             'center':[str(x) for x in center],'probes':probes}
        rows.append(row)
        print(json.dumps({'s':s,'triangle':triangle,'identities':len(identities),
                          'probes':[{'lambda':p['lambda'],'C':p['C_sign'],'dominance':p['projected_dominance'],
                                     'MC':p['MC_sign'],'masses':p['hard_mass_signs']} for p in probes]},sort_keys=True),flush=True)
    result={'status':'PASS','scope':'polynomial circuit identity; twelve projected relaxation points, no stationary or IG claim',
            'identity_count':sum(len(r['identity_names']) for r in rows),
            'records':rows,'elapsed_seconds':time.monotonic()-start}
    (HERE/'circuit_and_physical.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()
