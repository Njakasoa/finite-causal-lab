"""Single internal mathematical consultation requested by the user; one-hour timeout."""
from pathlib import Path
from hashlib import sha256
import argparse,json,os,signal,subprocess,time
HERE=Path(__file__).resolve().parent

def write(folder,name,doc):(folder/name).write_text(json.dumps(doc,indent=2)+'\n')

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output-directory',type=Path,default=HERE);args=ap.parse_args();folder=args.output_directory.resolve()
 assert not(folder/'run.json').exists(),'Do not relaunch an existing consultation.'
 folder.mkdir(parents=True,exist_ok=True)
 prompt=(HERE/'prompt_prepared.md').read_bytes();started=time.monotonic()
 argv=['/home/njakasoa/.local/bin/claude','-p','--model','claude-opus-5-5','--effort','high',
       '--safe-mode','--tools','','--strict-mcp-config','--no-session-persistence',
       '--permission-mode','dontAsk','--output-format','json']
 env=dict(os.environ);env['CLAUDE_CODE_MAX_OUTPUT_TOKENS']='128000'
 write(folder,'command.json',{'argv':argv,'timeout_seconds':3600,'max_output_tokens':128000,
       'prompt_sha256':sha256(prompt).hexdigest(),'transmitted_documents':['experiments/round73_claude/prompt_prepared.md'],
       'tools_enabled':False,'cwd':'/tmp','authorization_requirement':'User explicitly asked to use Claude CLI in WSL and most recently requested Claude Opus 5.5 High for deeper lab tasks with a one-hour timeout. This single prepared mathematical problem contains internal lab equations; no other files or repository access are transmitted. Earlier file-specific authorizations are not assumed to cover this content.'})
 timed_out=False
 with(folder/'result.json').open('wb')as out,(folder/'stderr.log').open('wb')as err:
  process=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=out,stderr=err,cwd='/tmp',env=env,start_new_session=True)
  write(folder,'run.json',{'status':'RUNNING','pid':process.pid,'timeout_seconds':3600,'prompt_sha256':sha256(prompt).hexdigest()})
  print(json.dumps({'status':'RUNNING','pid':process.pid,'timeout_seconds':3600}),flush=True)
  try:process.communicate(input=prompt,timeout=3600)
  except subprocess.TimeoutExpired:
   timed_out=True;os.killpg(process.pid,signal.SIGTERM)
   try:process.communicate(timeout=15)
   except subprocess.TimeoutExpired:os.killpg(process.pid,signal.SIGKILL);process.communicate()
 meta={'status':'TERMINAL_TIMEOUT'if timed_out else'TERMINAL','returncode':process.returncode,'timed_out':timed_out,
       'elapsed_seconds':time.monotonic()-started,'timeout_seconds':3600,'launched_once':True,
       'result_sha256':sha256((folder/'result.json').read_bytes()).hexdigest()}
 write(folder,'run.json',meta);print(json.dumps(meta),flush=True)
if __name__=='__main__':main()
