"""Exact audit of selected manual Claude48 identities; no exclusion imported."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round48_p11'))
from count_model import build,RAW,constant,variable,plus,times,scaled

def audit(s):
 a,r,p,q,la,nu=[variable(i) for i in range(6)];one=constant(1)
 sub=lambda x,y:plus(x,scaled(y,-1));mul=times;sc=scaled
 als=sub(a,sc(p,s));rs=plus(r,sc(q,s));T=plus(p,q);c=sub(sc(q,2),p);h=sub(sc(p,2),q)
 v0=plus(sc(a,6),sc(r,3),sc(p,-2*s),sc(q,s),constant(-3));ln=mul(la,nu)
 v=[one,sub(one,ln),la,nu,one];o=build(s,'high')
 hard=[((1,2,4),plus(constant(2),sc(r,-2),sc(als,-2))),((0,3,4),sc(r,2)),((0,2,5),sc(als,2)),((1,0,6),sub(one,rs)),((0,0,7),sub(rs,v0)),((1,0,7),v0)]
 L11=plus(constant(6),sc(a,-2),sc(r,-4),sc(rs,-2));L21=plus(constant(-6),sc(a,2),sc(r,4),als,sc(rs,2))
 soft=[((3,1,6),sub(constant(2),sc(rs,2))),((3,0,7),sub(constant(2),sc(a,2))),((2,1,7),plus(sc(a,2),sc(rs,2),constant(-2))),((3,3,4),sub(one,als)),((3,2,5),L11),((3,3,5),L21)]
 def physical(cells):
  out=[{} for _ in range(5)]
  for word,w in cells:
   for i,j in [(0,1),(0,2),(1,2)]:
    row=[x-y for x,y in zip(RAW[word[i]],RAW[word[j]])];val=plus(*(sc(x,k) for x,k in zip(v,row)))
    for n in range(5):out[n]=plus(out[n],sc(mul(w,val),row[n]))
  return out
 hv=physical(hard);sv=physical(soft)
 hclaim=[plus(mul(plus(constant(2),sc(r,-2),sc(als,-2)),plus(one,ln)),sc(sub(one,rs),2),v0),plus(constant(2),sc(r,2),sc(als,2),sc(mul(r,la),4),sc(ln,-4),sc(mul(als,nu),-2)),sc(mul(r,plus(one,la,sc(ln,-1))),4),sc(mul(als,plus(sc(nu,2),constant(-1),ln)),2),sub(sc(rs,2),v0)]
 sclaim=[plus(mul(sub(constant(2),sc(rs,2)),sub(one,la)),sc(mul(a,ln),2)),plus(constant(6),sc(a,-2),sc(rs,-2),mul(plus(constant(4),sc(a,-2),sc(rs,-2),sc(r,4)),la),sc(mul(als,nu),-2),sc(ln,-6)),plus(sc(r,4),mul(plus(constant(10),sc(a,-4),sc(rs,-4)),la),mul(plus(L11,sc(als,-2)),nu),mul(plus(constant(-4),sc(a,2),sc(r,-4),sc(rs,2)),ln)),plus(mul(L11,plus(sc(nu,2),constant(-2),sc(la,-1),sc(ln,2))),sc(mul(L21,plus(one,la,sc(ln,-1),sc(nu,-1))),-2)),plus(mul(sub(constant(2),sc(a,2)),sub(one,la)),sc(mul(rs,ln),2))]
 assert hv==hclaim and sv==sclaim,'ten physical rows'
 dot=lambda x,y:plus(*(mul(u,w) for u,w in zip(x,y)))
 u=[mul(q,a),p,mul(p,r),sc(mul(q,als),-1),sc(mul(p,rs),-1)]
 w=[sc(a,-2),constant(2),sc(r,2),sc(als,-1),rs]
 yy=[[{},r,sc(one,-1),{},{}],[sc(mul(p,rs),3),mul(h,a,rs),{},{},sc(mul(T,a),2)],[{},mul(T,als,rs),{},sc(mul(p,rs),3),sc(mul(c,als),-1)]]
 for y in yy:assert not dot(y,u) and not dot(y,w)
 expected=[sc(mul(p,r,sub(one,r)),-6),sc(mul(p,a,rs,plus(sc(mul(q,sub(one,a)),3),mul(T,sub(one,r)))),6),sc(mul(p,als,rs,sub(sc(mul(q,sub(one,a)),3),mul(c,sub(one,r)))),3)]
 assert [dot(y,o['b']) for y in yy]==expected
 corr=[plus(sc(mul(x,dot(u,v)),18),sc(mul(T,T,z,dot(w,v)),2)) for x,z in zip(u,w)]
 assert sub(mul(rs,corr[1]),sc(corr[4],2))==sc(mul(p,rs,dot(u,v)),54)
 assert plus(mul(rs,corr[1]),corr[4])==sc(mul(T,T,rs,dot(w,v)),6)
 sigma=plus(a,rs);Pl=plus(constant(10),sc(sigma,-4),sc(r,-4),sc(mul(r,sigma),2),sc(mul(r,r),-4))
 gh=mul(r,plus(constant(2),sc(r,-2),sc(als,-2),sc(mul(sub(one,r),la),4),sc(mul(als,nu),2)))
 gs=plus(sc(mul(r,sub(sigma,one)),2),mul(Pl,la),mul(sub(L11,sc(mul(als,sub(one,r)),2)),nu),sc(mul(plus(sigma,r,constant(-2)),ln),2))
 assert sub(hv[2],mul(r,hv[1]))==gh and sub(sv[2],mul(r,sv[1]))==gs
 # Positive endpoint lower bounds for s=-1; s=+1 has positive summands.
 if s==-1:
  assert sub(o['b'][2],sc(mul(p,q),2))==sc(mul(p,sub(one,r),sub(sc(r,3),q)),2)
  assert sub(o['b'][3],sc(mul(p,q),2))==mul(q,plus(sc(a,3),p),plus(one,sc(a,-1),sc(p,-1)))
 return dict(s=s,physical_rows=10,annihilator_identities=6,linear_products=3,correction_identities=2,G1_identities=2,beta_endpoint_identities=2 if s==-1 else 0)

def main():
 signal.alarm(120);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('claude_verification.json'));args=p.parse_args();rows=[audit(s) for s in (-1,1)]
 sig=variable(0);rr=scaled(plus(constant(3),scaled(sig,-1)),F(1,2))
 polynomial=plus(constant(10),scaled(sig,-4),scaled(rr,-4),scaled(times(rr,sig),2),scaled(times(rr,rr),-4))
 assert polynomial==times(plus(sig,constant(-1)),plus(constant(5),scaled(sig,-2)))
 result=dict(status='PASS',records=rows,Plambda_endpoint_identity=True,identities=49,scope='Selected manual Claude48 formulas independently checked exactly: physical rows, annihilator, products, correction isolation, G1 and beta endpoints. No universal exclusion or generic rank/finite-solution claim accepted from Claude.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
