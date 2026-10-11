"""Curate exact t-order proofs and two explicit asymmetric sign witnesses."""
from fractions import Fraction as F
from pathlib import Path
import json,signal

from .model import ALIGNED,physical_catalogue,reconstruct,serialize
from .pilot import cp_class,free_interval,weak_exposure
from .exact_roots import full_model,mass_name

HERE=Path(__file__).resolve().parent


def t_orders():
    rows=[]
    for index,card in physical_catalogue().items():
        context=card['contexts'][0];data=reconstruct(index,1,*context)
        rows.append({'index':index,'circuit':data['circuit'],'source_contexts':
                     list(card['contexts'])+list(card['removed_source_contexts']),
                     'physical_context':context,'physical_t_order':card['physical_t_order'],
                     't_polynomial':serialize(data['t']),
                     't_bernstein_corner_coefficients':list(map(str,card['t_bernstein_corner_coefficients'])),
                     'ordered_gap_bernstein_corner_coefficients':list(map(str,card['ordered_gap_bernstein_corner_coefficients'])),
                     'removed_source_contexts':card['removed_source_contexts']})
    return {'status':'EXACT_BILINEAR_BERNSTEIN_T_ORDER_CERTIFICATE','angular_domain':'0<a,b<1',
            'corner_order':[[0,0],[0,1],[1,0],[1,1]],'cards':42,'source_contexts':48,
            'physical_contexts':42,'outside_alignment_labels':sorted(set(physical_catalogue())-ALIGNED),
            'outside_alignment_physical_signed_contexts':72,'rows':rows,
            'strictness':'Every bilinear basis weight is positive in the open square. Each of t and order*(t-1) has four nonnegative coefficients and at least one strictly positive coefficient.',
            'scope':'Only positivity and strict order of t; no energetic exclusion or realizability inferred.'}


def sign_witnesses():
    l,r,A0,B0,sign=4,3,1,2,-1
    profile=F(A0,l),F(B0,r),F(1,l),F(1,r)
    data=full_model(48,sign,0,0,0)
    witnesses=[]
    for a,b in ((F(1,8),F(1,4)),(F(7,8),F(15,16))):
        point=profile+(a,b)
        values={name:data[name].evaluate(point) for name in ('A','B','Ga','Gb','t','y')}
        X=3*(profile[2]+profile[3])*values['B']/values['A']
        assert a!=b and weak_exposure(data,a,b)
        assert values['A']>0 and values['B']>0 and X<F(1,2) and X*values['t']<F(1,2)
        hard=free_interval(data['hard_base'],data['hard_direction'],profile)
        soft=free_interval(data['soft_base'],data['soft_direction'],profile)
        assert hard is not None and soft is not None
        negative=[mass_name(row) for row in data['masses'] if row['numerator'].evaluate(point)<0]
        assert negative
        witnesses.append({'a':str(a),'b':str(b),'values':{name:str(value) for name,value in values.items()},
                          'radially_stationary_scale_X':str(X),'w':str(X*values['t']),
                          'hard_margin_interval':hard,'soft_margin_interval':soft,
                          'negative_full_stationarity_mass_numerators':negative,
                          'angular_stationarity_established':False,'global_saddle_established':False})
    assert F(witnesses[0]['values']['Ga'])>0 and F(witnesses[0]['values']['Gb'])>0
    assert F(witnesses[1]['values']['Ga'])<0 and F(witnesses[1]['values']['Gb'])<0
    return {'status':'EXACT_ASYMMETRIC_COUNTEREXAMPLES_TO_NAIVE_GRADIENT_SIGNS',
            'index':48,'sign':sign,'context':[0,0,0],'l_r_A0_B0_sign':[l,r,A0,B0,sign],
            'profile':list(map(str,profile)),'CP_class':cp_class(l,r,A0,B0,sign),
            'witnesses':witnesses,
            'scope':'Both points satisfy positive integer populations, CP congruences, transport margins, weak soft exposure and X,w<1/2, but fail reconstructed stationarity mass signs. They refute uniform signs of individual Ga or Gb on that relaxation, not a conjecture about global saddles.'}


def main():
    signal.alarm(540)
    for name,data in (('t_order_certificate.json',t_orders()),('sign_counterexamples.json',sign_witnesses())):
        (HERE/name).write_text(json.dumps(data,indent=2,default=str)+'\n')
        print(name,data['status'])


if __name__=='__main__':main()
