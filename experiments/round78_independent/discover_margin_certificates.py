"""Discover exact uniform margin contradictions; absence proves nothing.

Every returned multiplier is checked by substitution in the source rows.
The exact historical simplex is a discovery tool, not a proof dependency.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import signal
import time

from experiments.round40_central.rational_lp import feasible
from experiments.round76_independent.check_inventory import verify as inventory
from experiments.round76_independent.linear import serialize
from .margin_cones import margins

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def find_certificate(source):
    a=[];b=[]
    for j in range(1,6):
        row=[r[j] for _,r,_ in source]
        a.extend((row,[-x for x in row]));b.extend((0,0))
    a.append([r[0] for _,r,_ in source]);b.append(0)
    a.append([-int(strict) for _,_,strict in source]);b.append(-1)
    weights=feasible(a,b)
    if weights is None:
        return None
    assert min(weights)>=0
    total=tuple(sum(w*r[j] for w,(_,r,_) in zip(weights,source)) for j in range(6))
    strict_weight=sum(w for w,(_,_,strict) in zip(weights,source) if strict)
    assert total[0]<=0 and all(x==0 for x in total[1:]) and strict_weight>=1
    return dict(weights=weights,total_row=total,strict_weight=strict_weight,
                active=[dict(name=name,row=row,strict=strict,weight=w)
                        for w,(name,row,strict) in zip(weights,source) if w])


def run(output):
    started=time.monotonic();out=[];per_label=defaultdict(list)
    source_inventory=inventory()
    for row in source_inventory['records']:
        if row['violates_eight_positive_categories']:
            continue
        contexts=sorted({(eh,lh,0 if eh==lh else order) for eh,lh,order,ab in row['contexts']})
        for context in contexts:
            for sign in (-1,1):
                source=margins(row['cells'],context,sign)
                certificate=find_certificate(source)
                record=dict(source_index=row['source_index'],rank=len(row['cells']),cells=row['cells'],
                            context=context,sign=sign,status='EXACT_UNIFORM_MARGIN_OBSTRUCTION' if certificate else 'NO_CERTIFICATE',
                            certificate=certificate)
                out.append(record);per_label[row['source_index']].append(record)
        # The complete line-oriented journal survives every later interruption.
        with output.with_suffix('.jsonl').open('a') as journal:
            for record in per_label[row['source_index']]:
                journal.write(json.dumps(serialize(record))+'\n')
    complete=[index for index,rows in per_label.items() if all(row['certificate'] for row in rows)]
    result=dict(status='EXACT_CERTIFICATES_DISCOVERED',elapsed_seconds=time.monotonic()-started,
                scope='Only substituted nonnegative Farkas identities establish exclusions. NO_CERTIFICATE is no claim.',
                parameters=dict(arithmetic='Fraction',all154IndependentSupports=True,allSC51Contexts=True,
                                hard_mass_parameter='theta',bothSigns=True,strictEightPopulations=True),
                summary=dict(status_counts=Counter(row['status'] for row in out),fully_excluded_supports=complete,
                             fully_excluded_rank_counts=Counter(per_label[i][0]['rank'] for i in complete),
                             records=len(out)),records=out,
                code_sha256={str(path.relative_to(ROOT)):hashlib.sha256(path.read_bytes()).hexdigest()
                             for path in (HERE/'margin_cones.py',HERE/'discover_margin_certificates.py',
                                          ROOT/'experiments/round40_central/rational_lp.py',
                                          ROOT/'experiments/round76_independent/model.py',
                                          ROOT/'experiments/round76_independent/check_inventory.py')})
    output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize({k:v for k,v in result.items() if k!='records'}),indent=2))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'margin_certificates.json')
    args=parser.parse_args();signal.alarm(540)
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'margin_certificates.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    if output.with_suffix('.jsonl').exists():raise FileExistsError(output.with_suffix('.jsonl'))
    run(output)


if __name__=='__main__':main()
