"""Build one exact continuous line certificate (each domain <570s alarm)."""
from pathlib import Path
import argparse,json,signal,time
from line_symbolic import full_model
from certificate_tools import make_certificate


def main():
    signal.alarm(570);p=argparse.ArgumentParser();p.add_argument('--s',type=int,choices=[-1,1],required=True);p.add_argument('--triangle',choices=['low','high'],required=True);p.add_argument('--output',type=Path);args=p.parse_args();start=time.monotonic()
    doc=full_model(args.s,args.triangle,'A>B','p10');certificate=make_certificate(doc,args.s,args.triangle)
    out=args.output or Path(__file__).with_name('certificate_s'+str(args.s)+'_'+args.triangle+'.json')
    out.write_text(json.dumps(certificate,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':certificate['status'],'s':args.s,'triangle':args.triangle,'charts':len(certificate['charts']),'basis_count':certificate['total_basis_count'],'elapsed_seconds':time.monotonic()-start},sort_keys=True))

if __name__=='__main__':main()
