"""Read-only archive summary; sole write is the required output argument."""
from collections import Counter
from pathlib import Path
import argparse,json,signal
HERE=Path(__file__).resolve().parent

def run():
    discoveries=[];families=[]
    for path in sorted(list(HERE.glob('probe_*_*.json'))+list(HERE.glob('triangle_*_*.json'))):
        row=json.loads(path.read_text());chosen=[r['chosen'] for r in row['rows'] if r['chosen'] is not None]
        module='triangle_retry' if path.name.startswith('triangle_') else 'probe'
        command=f"python3 -B -m experiments.round76_construct.{module} --index {row['index']} --sign {row['sign']}"
        if module=='probe' and row.get('angle_map','identity')!='identity':command+=f" --angle-map '{row['angle_map']}'"
        if row.get('dual_audit_reference'):command+=f" --dual-audit {row['dual_audit_reference']['path']}"
        command+=f' > experiments/round76_construct/{path.stem}.log 2>&1'
        discoveries.append({'archive':path.name,'index':row['index'],'sign':row['sign'],
                            'command_executed':command,'multiplier_bound_was_default':True,
                            'angle_map':row.get('angle_map','identity'),'bound':row['bound'],
                            'cells_processed':len(row['rows']),'passed':len(chosen),'complete':row.get('complete',False),
                            'source_counts':dict(Counter(r['source'] for r in chosen)),
                            'failed_cells':[r['number'] for r in row['rows'] if r['chosen'] is None],
                            'elapsed_seconds':row['elapsed_seconds']})
    for group in ('g188','g190','g206'):
        cert=json.loads((HERE/f'certificate_{group}.json').read_text());check=json.loads((HERE/f'verification_{group}.json').read_text())
        rows=[r for c in cert['cases'] for r in c['cells']]
        families.append({'group':group,'obligations':cert['obligations'],
                         'curation_command_executed':f'python3 -B -m experiments.round76_construct.curate --group {group} --output experiments/round76_construct/certificate_{group}.json > experiments/round76_construct/curate_{group}.log 2>&1',
                         'replay_command_executed':f'python3 -B -m experiments.round76_construct.check --certificate experiments/round76_construct/certificate_{group}.json --output /tmp/mm76_{group}_replay.json > experiments/round76_construct/check_{group}.log 2>&1',
                         'temporary_output':f'/tmp/mm76_{group}_replay.json','canonical_output':f'experiments/round76_construct/verification_{group}.json',
                         **{k:cert[k] for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
                         'profile_cells_by_case':[{'index':c['index'],'sign':c['sign'],'cells':len(c['cells'])} for c in cert['cases']],
                         'angle_map_counts':dict(Counter(r['angle_map'] for r in rows)),
                         'source_counts':dict(Counter(r['source'] for r in rows)),
                         'zero_multipliers':sum(r['c']=='0' and r['d']=='0' for r in rows),
                         'curation_seconds':cert['elapsed_seconds'],'replay_seconds':check['elapsed_seconds'],
                         'replay_status':check['status']})
    return {'status':'ARCHIVE_SUMMARY_ONLY_NO_ADDITIONAL_MATHEMATICAL_CALCULATION','discoveries':discoveries,'families':families,
            'totals':{k:sum(r[k] for r in families) for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces')},
            'one_own_scientific_process_at_a_time':True,'alarm_seconds_per_scientific_call':540,'frozen':False}

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();out=run();a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['totals']))
if __name__=='__main__':main()
