"""Freeze reviewed round78 evidence, excluding subsequent replay outputs."""
from hashlib import sha256
from pathlib import Path
import json
from .verify_leaves import ROOT,HERE,ALLOWED


def main():
    baseline=json.loads((HERE/'baseline.json').read_text())
    config=json.loads((HERE/'freeze_config.json').read_text())
    hashes={p:d for p,d in baseline['historical_sha256'].items() if p not in ALLOWED}
    for p,d in hashes.items():assert sha256((ROOT/p).read_bytes()).hexdigest()==d,p
    for p,d in config['leaf_manifest_sha256'].items():assert sha256((ROOT/p).read_bytes()).hexdigest()==d,p
    files=set()
    for directory in ('round78','round78_aligned','round78_independent','round78_boundary',
                      'round78_review','round78_claude_geometry','round78_claude_arithmetic'):
        for p in (ROOT/'experiments'/directory).rglob('*'):
            if not p.is_file() or '__pycache__' in p.parts:continue
            if p.parent==HERE and (p.name in ('manifest.json','session_terminal.md') or p.name.startswith('reproduction_')):continue
            files.add(p)
    files.update(ROOT/p for p in ('proofs/degree_six_catalogue_bridge.md','proofs/population_boundary_connectivity.md',
                                  'proofs/independent_profile_obstructions_78.md','reports/round78_review.md'))
    hashes.update({str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in files})
    result=dict(config,status='FROZEN_REVIEWED_ROUND78',base_commit=baseline['base_commit'],
                sha256=dict(sorted(hashes.items())),major_breakthrough_established=False,private_claude74_transmitted_in_round78=False,private74_followup_authorized_separately_round79=True)
    (HERE/'manifest.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=result['status'],inventory_entries=len(hashes),new_files=len(files))))


if __name__=='__main__':main()
