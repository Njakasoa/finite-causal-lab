"""One authorized Opus5.5High review; explicit one-hour timeout, no tools."""
from pathlib import Path
from hashlib import sha256
import json,os,signal,subprocess,time
HERE=Path(__file__).resolve().parent

def write(name,doc):
 (HERE/name).write_text(json.dumps(doc,indent=2)+'\n')

def main():
 prompt=(HERE/'prompt_prepared.md').read_bytes();started=time.monotonic()
 argv=['/home/njakasoa/.local/bin/claude','-p','--model','claude-opus-5-5','--effort','high',
       '--safe-mode','--tools','','--strict-mcp-config','--no-session-persistence',
       '--permission-mode','dontAsk','--output-format','json']
 env=dict(os.environ);env['CLAUDE_CODE_MAX_OUTPUT_TOKENS']='64000'
 write('command.json',{'argv':argv,'timeout_seconds':3600,'max_output_tokens':64000,
       'prompt_sha256':sha256(prompt).hexdigest(),'transmitted_documents':['experiments/round67_claude/prompt_prepared.md'],
       'tools_enabled':False,'cwd':'/tmp','source_of_timeout':'User instruction:2026-10-11,one hour replaces previous unlimited duration.'})
 timed_out=False
 with(HERE/'result.json').open('wb')as out,(HERE/'stderr.log').open('wb')as err:
  process=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=out,stderr=err,cwd='/tmp',env=env,start_new_session=True)
  write('run.json',{'status':'RUNNING','pid':process.pid,'timeout_seconds':3600,'prompt_sha256':sha256(prompt).hexdigest()})
  print(json.dumps({'status':'RUNNING','pid':process.pid,'timeout_seconds':3600}),flush=True)
  try:process.communicate(input=prompt,timeout=3600)
  except subprocess.TimeoutExpired:
   timed_out=True;os.killpg(process.pid,signal.SIGTERM)
   try:process.communicate(timeout=15)
   except subprocess.TimeoutExpired:os.killpg(process.pid,signal.SIGKILL);process.communicate()
 meta={'status':'TERMINAL_TIMEOUT'if timed_out else'TERMINAL','returncode':process.returncode,'timed_out':timed_out,
       'elapsed_seconds':time.monotonic()-started,'timeout_seconds':3600,'launched_once':True,
       'result_sha256':sha256((HERE/'result.json').read_bytes()).hexdigest()}
 write('run.json',meta);print(json.dumps(meta),flush=True)
if __name__=='__main__':main()
