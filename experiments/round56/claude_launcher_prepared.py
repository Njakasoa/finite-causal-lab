from pathlib import Path
import subprocess,time,json,hashlib
root=Path('/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab');folder=root/'experiments/round56_claude';prompt=(root/'experiments/round56/claude_prompt_prepared.md').read_bytes();(folder/'prompt.txt').write_bytes(prompt)
argv=['/home/njakasoa/.local/bin/claude','-p','--model','claude-opus-5-5','--effort','high','--tools','','--strict-mcp-config','--no-session-persistence','--permission-mode','dontAsk','--output-format','json']
(folder/'command.json').write_text(json.dumps(dict(argv=argv,timeout_seconds=None,authorized_documents=[],scope='Self-contained finite geometry problem: lower quadratic exposure of a categorical count configuration. Only the prepared prompt is transmitted; no other repository documents.',prompt_sha256=hashlib.sha256(prompt).hexdigest()),indent=2)+'\n')
start=time.monotonic()
with (folder/'result.json').open('wb')as out,(folder/'stderr.log').open('wb')as err:result=subprocess.run(argv,input=prompt,stdout=out,stderr=err,cwd='/tmp')
meta=dict(returncode=result.returncode,timed_out=False,elapsed_seconds=time.monotonic()-start);(folder/'run.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta))
