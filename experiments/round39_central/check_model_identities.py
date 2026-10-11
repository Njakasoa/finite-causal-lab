"""Compare two independent generic constructions by polynomial identities."""
from pathlib import Path
from time import monotonic
import argparse,json,signal
from independent_piA import reduction
from symbolic_reduction import cleared,inverse_reduction


def build():
    rows=[]
    names=['K','d','D','N','NX','NU','critical']
    for s in [-1,1]:
        for triangle in ['low','high']:
            independent=reduction(s,triangle)
            constructed=inverse_reduction(cleared('1000','A<B',triangle,4,s))
            for name in names:
                if independent[name]!=constructed[name]:
                    raise ValueError('generic polynomial identity: '+str((s,triangle,name)))
            rows.append({'s':s,'triangle':triangle,'identities':names,'status':'PASS'})
    return {'status':'PASS','generic_model_identities':28,'rows':rows}


def main():
    signal.alarm(570)
    parser=argparse.ArgumentParser();parser.add_argument('--report',type=Path)
    args=parser.parse_args();start=monotonic();report=build()
    report['elapsed_seconds']=monotonic()-start
    if args.report:args.report.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
