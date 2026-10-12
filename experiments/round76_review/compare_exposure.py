"""Check exact scientific agreement of discovery and final dual audits.

This comparison is only for the initial audit references used in discovery.
Final reproducibility keeps the full dependency map and removes elapsed time only.
"""
from pathlib import Path
import argparse,hashlib,json,signal,time

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args();signal.alarm(540);started=time.monotonic()
    comparisons=[];paths=[Path(__file__),HERE/'exposure.py']
    for group in ('target','other'):
        initial=HERE/f'dual_{group}/exposure_verification.json'
        final=HERE/f'final_auxiliary/exposure_{group}/exposure_verification.json'
        before=json.loads(initial.read_text());after=json.loads(final.read_text())
        for row in after['rows']:
            assert row.pop('all_column_incidence_rank')==6
            assert row.pop('tight_column_incidence_rank')==6
            assert row.pop('missing_slacks_independent_of_dual_gauge') is True
        for value in (before,after):
            value.pop('elapsed_seconds');value.pop('read_dependencies_sha256')
        assert before==after
        paths.extend((initial,final))
        comparisons.append(dict(group=group,domains=before['checked_domains'],
                                missing_columns=before['checked_missing_columns'],
                                every_scientific_field_identical=True,additional_rank_checks_verified=True))
    output=dict(status='PASS_INITIAL_AND_FINAL_DUAL_CONTENT_AGREEMENT',comparisons=comparisons,
                scope='Initial discovery-reference comparison only; dependency changes and elapsed time are excluded. Final replay excludes elapsed time only.',
                elapsed_seconds=time.monotonic()-started,
                read_dependencies_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'initial_final_dual_agreement.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,sort_keys=True))


if __name__=='__main__':main()
