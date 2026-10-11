"""Exact algorithm checks for repeated/end roots and zero t slopes."""
from fractions import Fraction as F
from pathlib import Path
import json
import signal
from experiments.round69_construct.search import isolated_roots,mul,add,scale,val


def main():
    signal.alarm(540)
    factors=[[-F(1,2),F(1)],[-F(1,2),F(1)],[-F(3,4),F(1)],[-F(1),F(1)],[-F(1,2),F(0),F(1)]]
    poly=[F(1)]
    for factor in factors:poly=mul(poly,factor)
    roots=isolated_roots(poly)
    assert len(roots)==3
    assert sum(root.sign([-F(1,2),F(1)])==0 for root in roots)==1
    assert sum(root.sign([-F(3,4),F(1)])==0 for root in roots)==1
    assert sum(root.sign([-F(1,2),F(0),F(1)])==0 for root in roots)==1
    assert all(root.sign([-F(1),F(1)])<0 for root in roots)
    # A repeated resultant root at which both affine equations vanish.
    factor=[-F(3,4),F(1)]
    angular=(factor,factor);radial=(scale(factor,2),scale(factor,3))
    E=add(mul(angular[0],radial[1]),scale(mul(angular[1],radial[0]),-1))
    root,=isolated_roots(E)
    assert all(root.sign(part)==0 for part in angular+radial)
    # Angular t slope is zero; the radial equation still determines t=2.
    angular=(factor,[F(0)]);radial=([-F(2)],[F(1)])
    E=add(mul(angular[0],radial[1]),scale(mul(angular[1],radial[0]),-1))
    root,=isolated_roots(E)
    assert root.sign(angular[1])==0 and root.sign(radial[1])>0 and root.sign(angular[0])==0
    out={'status':'PASS_EXACT_ROOT_ALGORITHM_CHECKS','checks':['repeated_root_square_free','lower_endpoint_included','upper_endpoint_excluded','algebraic_root_exact_sign','two_zero_t_slopes_preserved','zero_angular_slope_radial_pivot'],'roots':[root.record() for root in roots]}
    (Path(__file__).resolve().parent/'selfcheck.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))


if __name__=='__main__':main()
