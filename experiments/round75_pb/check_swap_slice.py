"""Bounded disjoint-part interface for the already verified exact PB checker.

No mathematics is duplicated or changed.  Each selected context calls the
same check_context function as the 47-context canonical run.  Merging checks
exact catalogue coverage, disjointness and the canonical polynomial hashes.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from .check_swap_decomposition import check_context,output_file

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def catalogue():
    cards=json.loads((ROOT/'experiments/round74/remaining_cards.json').read_text())['cards']
    rows={row['index']:row for row in cards}
    remaining=json.loads((ROOT/'experiments/round74/remaining_after.json').read_text())['remaining']
    contexts=[(rows[row['index']],sign) for row in remaining for sign in row['open_signs']]
    assert len(contexts)==47
    assert len({(row['index'],sign) for row,sign in contexts})==47
    return contexts


def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser()
    ap.add_argument('--start',type=int,default=0)
    ap.add_argument('--stop',type=int,default=47)
    ap.add_argument('--merge',nargs=2,type=Path,metavar=('FIRST','SECOND'))
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    contexts=catalogue()
    expected=[[row['index'],sign] for row,sign in contexts]
    sources=(HERE/'check_swap_decomposition.py',Path(__file__).resolve(),ROOT/'experiments/round74/remaining_cards.json',ROOT/'experiments/round74/remaining_after.json')
    hashes={str(path.relative_to(ROOT)):sha256(path.read_bytes()).hexdigest() for path in sources}
    if args.merge:
        reports=[json.loads(path.read_text()) for path in args.merge]
        keys=[key for report in reports for key in report['selected_context_keys']]
        assert keys==expected
        assert len({tuple(key) for key in keys})==47
        assert all(report['sha256']==hashes for report in reports)
        records=[record for report in reports for record in report['records']]
        assert [[record['index'],record['sign']] for record in records]==expected
        canonical=json.loads((HERE/'pb_swap_verification.json').read_text())
        assert records==canonical['records']
        result={'status':'PASS_EXACT_PB_DISJOINT_24_23_PARTITION','signed_contexts':47,
                'part_sizes':[len(report['records']) for report in reports],
                'exact_coverage_disjoint_and_equal_to_canonical_full_run':True,
                'selected_context_keys':keys,'new_exclusions':[],
                'source_part_files':list(map(str,args.merge)),
                'source_part_sha256':[sha256(path.read_bytes()).hexdigest() for path in args.merge],
                'sha256':hashes,'elapsed_seconds':time.monotonic()-started}
        assert result['part_sizes']==[24,23]
    else:
        assert 0<=args.start<args.stop<=47
        selected=contexts[args.start:args.stop]
        records=[check_context(row,sign) for row,sign in selected]
        canonical=json.loads((HERE/'pb_swap_verification.json').read_text())
        assert records==canonical['records'][args.start:args.stop]
        result={'status':'PASS_EXACT_PB_SWAP_SELECTED_PART_NO_NEW_EXCLUSION',
                'start':args.start,'stop':args.stop,'signed_contexts':len(records),
                'selected_context_keys':expected[args.start:args.stop],
                'full_catalogue_context_keys':expected,'records':records,
                'equal_to_canonical_full_run':True,'new_exclusions':[],
                'sha256':hashes,'elapsed_seconds':time.monotonic()-started}
    destination=output_file(args.output)
    destination.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':result['status'],'signed_contexts':result['signed_contexts'],
                      'elapsed_seconds':result['elapsed_seconds'],'output':str(destination)}),flush=True)


if __name__=='__main__':main()
