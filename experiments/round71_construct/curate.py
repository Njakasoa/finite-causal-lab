"""Export the three fixed rational witnesses; no search during export."""
import argparse
from pathlib import Path
import hashlib
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def coefficient_hash(degrees,values):
    payload={'degrees':degrees,'coefficients':values}
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'certificate.json');args=parser.parse_args();assert not args.output.exists()
    source=json.loads((HERE/'separator_candidates.json').read_text());cases=[]
    assert source['strict_candidates']==3
    for number,row in enumerate(source['cases']):
        assert row['status']=='STRICT_CANDIDATE'
        coeffs={name:[value for index,value in row[key]] for name,key in (('A1','A1_coefficients'),('separator','separator_coefficients'))}
        normalized={name:{'q_division_degree':item['q_division'],'q_clearing_degree':item['L_multiplication']} for name,item in row['normalizations'].items()}
        cases.append({'number':number,'k':row['k'],'z_interval':row['z_interval'],'L_coefficients':row['L_coefficients'],
                      'orientation':1,'mu':row['mu'],'nu':row['nu'],'source_normalizations':normalized,
                      'tensor_degrees':row['tensor_degrees'],'coefficient_order':'lexicographic(x,v,tau)',
                      'coefficients':coeffs,'coefficient_hashes':{name:coefficient_hash(row['tensor_degrees'],values) for name,values in coeffs.items()},
                      'minimum_coefficients':{'A1':row['A1_minimum'],'separator':row['separator_minimum']}})
    deps=('experiments/round68_review/full_stationarity.py','experiments/round70_analytic/integer_reduction.md','experiments/round70_analytic/normal_reparam.md')
    out={'schema':'finite-causal-lab.normal-compatibility-separator.v1','context':{'index':114,'sign':-1,'eh':1,'lh':0,'order':1},
         'profile':'A=1,k=r−b0,p=zq,alpha=zq,rho=1−kq,z=p/q=r/l,q=1/r',
         'definitions':{'angular':'A0+A1*t','radial':'R0+R1*t','N_h':'N0+N1*t','T0':'1+a−a²',
                        'E':'A0*R1−A1*R0','Fexp':'A0+A1*T0','Ftheta':'A1*N0−N1*A0',
                        'source_hat':'L(z)^q_clearing_degree*source/q^q_division_degree',
                        'separator':'orientation*E_hat−mu*Fexp_hat−nu*Ftheta_hat'},
         'substitution':'z=low+(high−low)*x,q=v/L(z),a=(1+tau)/2; x,v,tau in[0,1]',
         'physical_strictness':'q>0,L>0,A1>0; theta>=0 and zero masses admitted; no energy matrix inverse',
         'cases':cases,'discovery_data_sha256':hashlib.sha256((HERE/'separator_candidates.json').read_bytes()).hexdigest(),
         'source_dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in deps}}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':'EXPORTED_FIXED_EXACT_SEPARATOR_CERTIFICATE','cases':len(cases),'sha256':hashlib.sha256(args.output.read_bytes()).hexdigest()}),flush=True)


if __name__=='__main__':main()
