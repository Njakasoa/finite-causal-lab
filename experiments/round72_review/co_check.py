"""Independent category means and CO contradictions for12 mixed labels.

All conditional mean denominators are category marginals, positive under
the stated eight-population contract. No new root/analytic model is imported.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse,json,signal,time,sys
from .inventory import rebuild
from .energy import construct,dot
from .exposure_check import bernstein
from experiments.round62_pure_cube.universal_polynomial import Poly,variable

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
CANDIDATES={50:'AH_half',52:'a_le_b',53:'a_le_b',74:'SL_half',75:'SL_half',
            76:'b_le_a',77:'b_le_a',107:'SL_half_product',108:'SL_half_product',
            163:'a_le_b',172:'SL_half',173:'b_le_a'}


def counts(layer,kind,ix):
    """Category counts AL0,AL1,AH0,AH1,SL0,SL1,SH0,SH1."""
    out=[0]*8
    if kind=='cube':
        i,j,k=ix
        for offset,mark in (((0,i),(2,j),(4,k)) if layer==1 else ((2,i),(0,j),(6,k))):
            out[offset+mark]+=1
    else:
        n,mark=ix
        offset,singleton=(0,6) if layer==1 else (2,4)
        out[offset]=2-n;out[offset+1]=n;out[singleton+mark]=1
    assert sum(out)==3
    return out


def companions(data,layer,group):
    own={'AH':2,'SL':4,'SH':6}[group]
    V=data['V'];potentials=(Poly(0),V[0],V[1],V[1]+V[2],Poly(0),V[3],Poly(0),V[4])
    cells,base,direction,target=data['layers'][layer-1]
    values=[[],[]];details=[]
    for kind,ix in cells:
        n=counts(layer,kind,ix);total=dot(n,potentials)
        details.append((n,total))
        for mark in (0,1):
            if n[own+mark]:values[mark].append(total-potentials[own+mark])
    assert values[0] and values[1]
    return values,details,potentials,own


def conditional_identity(data,sign,group):
    alpha,rho,p,q,a,b=map(variable,range(6));S=p+q
    fraction={'AH':rho,'SL':alpha-sign*p,'SH':rho+sign*q}[group]
    covector={'AH':(Poly(0),-rho,Poly(1),Poly(0),Poly(0)),
              'SL':(Poly(0),-fraction,Poly(0),Poly(1),Poly(0)),
              'SH':(Poly(0),fraction,Poly(0),Poly(0),Poly(1))}[group]
    population_scale=p if group in ('AH','SH') else q
    multiplicity=2 if group=='AH' else 1
    target_charge=3*multiplicity*population_scale*fraction*(1-fraction)
    assert not(dot(covector,data['charge'])-target_charge).terms
    deltas=[]
    for layer in (1,2):
        values,details,potentials,own=companions(data,layer,group)
        cells,base,direction,target=data['layers'][layer-1]
        total_scale={'AH':(2,4),'SL':(2,1),'SH':(1,2)}[group][layer-1]
        for mark in (0,1):
            expected=total_scale*(fraction if mark else 1-fraction)
            actual=sum((mass*n[own+mark] for mass,(n,total) in zip(base,details)),Poly(0))
            assert not(actual-expected).terms
            assert sum(slope*n[own+mark] for slope,(n,total) in zip(direction,details))==0
        layer_deltas=[]
        for masses in (base,direction):
            sums=[sum((mass*n[own+mark]*(total-potentials[own+mark])
                       for mass,(n,total) in zip(masses,details)),Poly(0)) for mark in (0,1)]
            layer_deltas.append(sums[1]*(1-fraction)-sums[0]*fraction)
        deltas.append(layer_deltas)
    contrast={'AH':a,'SL':b,'SH':data['t']}[group]
    expected=6*S*target_charge*contrast-data['H']*deltas[0][0]-data['Js']*deltas[1][0]
    assert not(dot(covector,data['r'])-expected).terms
    assert not(dot(covector,data['changes'][0])+data['H']*deltas[0][1]).terms
    assert not(dot(covector,data['changes'][1])+data['Js']*deltas[1][1]).terms
    return {'group':group,'positive_fraction':str({'AH':'rho','SL':'alpha_s','SH':'rho_s'}[group]),
            'layer_marginal_multiplicities':{'AH':(2,4),'SL':(2,1),'SH':(1,2)}[group],
            'full_CO_covector_and_both_free_mass_directions':'PASS'}


def polynomial2(p):
    assert all(not any(key[:4]) for key in p.terms)
    return [[list(key[4:]),str(value)] for key,value in sorted(p.terms.items())]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'co_verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    alpha,rho,p,q,a,b=map(variable,range(6))
    rows=rebuild();results=[];coefficient_slots=positive=pair_bounds=0;mean_identities=0
    for row in rows:
        if row['index'] not in CANDIDATES:continue
        physical=[r for r in row['contexts'] if r['circuit_t_order_consistent']]
        context=tuple(physical[0]['context'][:3]);mode=CANDIDATES[row['index']]
        data=construct(row,context,-1)
        bounds={'SH':(Poly(-1),Poly(-1))}
        if mode.startswith('SL_'):bounds['SL']=(Poly(-1),-a)
        if mode=='AH_half':bounds['AH']=(Poly(-1),Poly(-1))
        bound_records=[]
        for group,layer_bounds in bounds.items():
            for layer,lower in enumerate(layer_bounds,1):
                (unmarked,marked),unused1,unused2,unused3=companions(data,layer,group)
                records=[]
                for one in marked:
                    for zero in unmarked:
                        difference=one-zero-lower
                        coefficients,degrees=bernstein(difference)
                        assert min(coefficients.values())>=0,(row['index'],group,layer,'bad lower bound')
                        flat=[str(coefficients[key]) for key in sorted(coefficients)]
                        pair_bounds+=1;coefficient_slots+=len(flat)
                        positive+=sum(v>0 for v in coefficients.values())
                        records.append({'difference_minus_bound':polynomial2(difference),'degrees':degrees,
                                        'coefficients':flat})
                bound_records.append({'group':group,'layer':layer,'lower_bound':polynomial2(lower),'pairs':records})
        if mode in ('a_le_b','b_le_a'):
            price=row['fiber'][0]+row['fiber'][1]*data['t'];exposure=[]
            for kind,ix in row['cells']:
                if kind!='line':continue
                n,mark=ix
                if n:exposure.append(price-data['y']-(n-1)*a-mark*b)
                if n<2:exposure.append(data['y']+n*a+mark*b-price)
            necessary=b-a if mode=='a_le_b' else a-b
            assert any(not(v-necessary).terms for v in exposure)
            target=a*(1-b) if mode=='a_le_b' else b*(1-a)
            assert not(data['t']-target).terms
            contradiction='Shigh t>=1/2; exposure gives a<=b or b<=a, hence t<=u(1-u)<=1/4'
        elif mode=='SL_half':
            assert not(data['t']-a*(1-b)).terms
            contradiction='Shigh t>=1/2; Slow gives b>1/2 since a<1 and 0<f_L<1; t=a(1-b)<1/2'
        elif mode=='SL_half_product':
            assert not(data['t']-(1-a)*(1-b)).terms
            contradiction='Shigh t>=1/2; Slow gives b>1/2; t=(1-a)(1-b)<1/2'
        else:
            assert mode=='AH_half' and not(data['t']-b*(1-a)).terms
            contradiction='Shigh t>=1/2; Ahigh gives a>=1/2; b<1 implies t=b(1-a)<1/2'
        identities=[]
        for sign in (-1,1):
            current=data if sign==-1 else construct(row,context,sign)
            for group in bounds:
                identities.append({'sign':sign,**conditional_identity(current,sign,group)})
                mean_identities+=1
        results.append({'index':row['index'],'context':context,'mode':mode,
                        'bounds':bound_records,'conditional_identities':identities,
                        'contradiction':contradiction,'masses_may_vanish':True,
                        'conditional_denominator_requirement':'All eight populations strictly positive; category fractions and complements >0 in both layers'})
        diagonal_t=data['t'].substitute([alpha,rho,p,q,a,a])
        if row['index'] not in (107,108):
            assert not(diagonal_t-a*(1-a)).terms
            results[-1]['diagonal_direct_obstruction']='t=a(1-a)<=1/4 while Shigh>=1/2; extra line does not alter the soft SH cube companions'
        else:
            results[-1]['diagonal_direct_obstruction']='Seven-column support remains exact on a=b; Slow argument is unchanged'
        print(row['index'],mode,'PASS',flush=True)
    assert len(results)==12
    assert not any(name.startswith(('experiments.round72.','experiments.round72_analytic.','experiments.round72_construct.')) for name in sys.modules)
    deps=['experiments/round72_review/co_check.py','experiments/round72_review/exposure_check.py',
          'experiments/round72_review/model.py','experiments/round72_review/inventory.py','experiments/round72_review/energy.py',
          'experiments/round51/soft_orders.json','experiments/round62_pure_cube/universal_polynomial.py']
    out={'status':'PASS_INDEPENDENT_CATEGORY_CO_OBSTRUCTIONS_TWELVE_MIXED_LABELS',
         'labels':sorted(CANDIDATES),'signed_labels':24,'category_pair_lower_bounds':pair_bounds,
         'coefficient_slots':coefficient_slots,'positive_coefficients':positive,
         'conditional_CO_identities_including_both_free_mass_directions':mean_identities,
         'f_H':'(2q-p)/(3p)=c/(3r); 1-f_H=2(2p-q)/(3p)=2h/(3r)',
         'f_L':'2(2q-p)/(3q)=2c/(3l); 1-f_L=(2p-q)/(3q)=h/(3l)',
         'CO_X_upper_bound':'X<=1/2 under global stationary optimal contract',
         'support_scope':'Support contained in7 away from the recorded diagonal extra-column branches; for these12, the diagonal is excluded directly by Shigh, independently of DL65',
         'diagonal_direct_obstructions':12,
         'zero_masses_admitted':True,'singular_matrices_admitted':True,
         'all_mixed_labels_excluded':False,'compiled_formalization':False,
         'rows':results,'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('rows','dependencies_sha256')},ensure_ascii=False))


if __name__=='__main__':main()
