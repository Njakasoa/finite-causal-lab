"""Independent rational interval checks of the bounded Newton discoveries.

The root72 implementation and floating code are not imported.  The normalised
mass matrix is reconstructed from local RREF bases; exact contraction boxes
certify roots when possible.  Negative necessary signs reject a whole box.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time

from .model import Poly,dot,reconstruct,same,variable
from .pilot import collapsed

HERE=Path(__file__).resolve().parent


def mass_name(row):
    return '%d_%s_%s'%(row['layer'],row['kind'],''.join(map(str,row['cell'])))


def full_model(index,sign,eh,lh,order):
    """Re-anchor both local RREF kernels and solve a constant ±1 minor."""
    data=reconstruct(index,sign,eh,lh,order)
    alpha,rho,p,q,a,b=map(variable,range(6));S=p+q
    J,K,e,L=data['circuit'];d=2*lh-1
    hindex=data['hard_cells'].index(('cube',(0,1,1)))
    sindex=data['soft_cells'].index(('line',(e+1,L)))
    hscale,sscale=data['hard_direction'][hindex],data['soft_direction'][sindex]
    assert hscale and sscale
    hd=tuple(v/hscale for v in data['hard_direction'])
    sd=tuple(v/sscale for v in data['soft_direction'])
    hanchor,sanchor=data['hard_base'][hindex],data['soft_base'][sindex]
    hb=tuple(m-hanchor*k for m,k in zip(data['hard_base'],hd))
    sb=tuple(m-sanchor*k for m,k in zip(data['soft_base'],sd))
    dh=tuple(v*(1/hscale) for v in data['changes'][0])
    ds=tuple(v*(1/sscale) for v in data['changes'][1])
    r=tuple(v-hanchor*h-sanchor*s for v,h,s in zip(data['r'],dh,ds))
    H,Js=3*S*(2*q-p),3*S*(2*p-q)
    nh=(eh+a*b,Poly(-1),-b,-a,Poly(lh))
    ns=tuple(map(Poly,(-J,1,e,L,-K)))
    for actual,expected in zip(dh,(H*v for v in nh)):same(actual,expected)
    for actual,expected in zip(ds,(-a*Js*v for v in ns)):same(actual,expected)
    A,B=data['A'],data['B'];same(A,dot(data['V'],r))
    residual=tuple(A*c-B*v for c,v in zip(data['charge'],r))
    Nh=d*(residual[4]+K*residual[1]);Ns=-d*(residual[4]+lh*residual[1])
    cleared=tuple(2*(v-Nh*h+Ns*s) for v,h,s in zip(residual,nh,ns))
    expected=(-a*data['Ga']-b*data['Gb'],Poly(0),data['Ga'],data['Gb'],Poly(0))
    for actual,wanted in zip(cleared,expected):same(actual,wanted)
    masses=[]
    for layer,cells,base,direction,denominator,numerator in (
        (1,data['hard_cells'],hb,hd,H*B,Nh),(2,data['soft_cells'],sb,sd,a*Js*B,Ns)):
        for (kind,cell),mass,k in zip(cells,base,direction):
            masses.append(dict(layer=layer,kind=kind,cell=cell,base=mass,direction=k,
                               denominator=denominator,numerator=denominator*mass+k*numerator))
    return dict(data,r=r,Nh=Nh,Ns=Ns,H=H,J=Js,masses=masses,
                hard_normal_base=hb,soft_normal_base=sb,hard_normal_direction=hd,soft_normal_direction=sd,
                scale_bounds={'X':A-6*S*B,'w':A-6*S*data['t']*B})


def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def multiply(x,y):
    values=[u*v for u in x for v in y]
    return min(values),max(values)
def scale(x,c):return multiply(x,(c,c))
def absolute_bound(x):return max(abs(x[0]),abs(x[1]))


def derivative(poly,axis):
    out={}
    for key,value in poly.items():
        if key[axis]:
            shifted=list(key);shifted[axis]-=1
            out[tuple(shifted)]=value*key[axis]
    return out


def evaluate(poly,point):
    return sum((v*point[0]**i*point[1]**j for (i,j),v in poly.items()),F(0))


def interval(poly,box):
    powers=[]
    for axis in (0,1):
        values=[(F(1),F(1))]
        for unused in range(max((key[axis] for key in poly),default=0)):
            values.append(multiply(values[-1],box[axis]))
        powers.append(values)
    out=(F(0),F(0))
    for (i,j),value in poly.items():
        out=add(out,scale(multiply(powers[0][i],powers[1][j]),value))
    return out


def tight_interval(poly,box):
    """Centre plus mean-value derivative bounds; valid on the entire box."""
    center=tuple((lo+hi)/2 for lo,hi in box)
    value=evaluate(poly,center);out=(value,value)
    for axis in (0,1):
        delta=(box[axis][0]-center[axis],box[axis][1]-center[axis])
        out=add(out,multiply(interval(derivative(poly,axis),box),delta))
    return out


def contraction(ga,gb,center,radius):
    jac=[[derivative(poly,axis) for axis in (0,1)] for poly in (ga,gb)]
    j=[[evaluate(poly,center) for poly in row] for row in jac]
    determinant=j[0][0]*j[1][1]-j[0][1]*j[1][0]
    if not determinant:return None
    inverse=[[j[1][1]/determinant,-j[0][1]/determinant],
             [-j[1][0]/determinant,j[0][0]/determinant]]
    box=tuple((c-radius,c+radius) for c in center)
    jrange=[[interval(poly,box) for poly in row] for row in jac]
    M=[]
    for i in (0,1):
        row=[]
        for k in (0,1):
            value=(F(i==k),F(i==k))
            for ell in (0,1):value=add(value,neg(scale(jrange[ell][k],inverse[i][ell])))
            row.append(value)
        M.append(row)
    f=[evaluate(poly,center) for poly in (ga,gb)]
    offsets=[sum(inverse[i][j]*f[j] for j in (0,1)) for i in (0,1)]
    contractions=[sum(absolute_bound(value) for value in row) for row in M]
    image_bounds=[abs(offset)+radius*c for offset,c in zip(offsets,contractions)]
    if not all(c<1 for c in contractions) or not all(b<radius for b in image_bounds):return None
    return {'method':'RATIONAL_BANACH_CONTRACTION_ON_CLOSED_BOX',
            'center':list(map(str,center)),'radius':str(radius),
            'box':[[str(lo),str(hi)] for lo,hi in box],
            'inverse_center_jacobian':[[str(v) for v in row] for row in inverse],
            'center_residual':list(map(str,f)),
            'contraction_row_bounds':list(map(str,contractions)),
            'image_distance_from_center_bounds':list(map(str,image_bounds)),
            'root_exists_and_is_unique_in_box':True}


def necessary_polynomials(data):
    a,b=variable(4),variable(5);t,y=data['t'],data['y']
    out={'a':a,'1-a':1-a,'b':b,'1-b':1-b,'t':t,'A':data['A'],'B':data['B']}
    order=data['context'][2]
    if order:out['ordered_t_gap']=order*(t-1)
    out.update({mass_name(row):row['numerator'] for row in data['masses']})
    out.update({f'scale_{name}':poly for name,poly in data['scale_bounds'].items()})
    J,K,e,L=data['circuit'];phase=J+K*t
    for kind,cell in data['soft_cells']:
        if kind=='cube':
            I,j,k=cell
            out['soft_cube_'+''.join(map(str,cell))]=(1-2*I)*(j+k*t-phase)
        else:
            n,mark=cell;low,high=y+mark*b,y+a+mark*b
            prefix='soft_line_'+''.join(map(str,cell))
            if n==0:out[prefix]=low-phase
            elif n==1:out[prefix+'_lower']=phase-low;out[prefix+'_upper']=high-phase
            else:out[prefix]=phase-high
    return out


def run():
    started=time.monotonic();source=json.loads((HERE/'newton_pilot.json').read_text())
    cache={};rows=[];counters={}
    for number,row in enumerate(source['roots']):
        key=row['index'],row['sign'],tuple(row['context'])
        if key not in cache:cache[key]=full_model(key[0],key[1],*key[2])
        data=cache[key]
        l,r,A0,B0,sign=row['profile'];profile=F(A0,l),F(B0,r),F(1,l),F(1,r)
        ga,gb=(collapsed(data[name],profile) for name in ('Ga','Gb'))
        center=F(str(row['a'])),F(str(row['b']))
        certificate=None
        for radius in (F(1,10**7),F(1,10**6),F(1,10**5),F(1,10**4)):
            certificate=contraction(ga,gb,center,radius)
            if certificate is not None:break
        out={'number':number,'index':key[0],'sign':key[1],'context':key[2],
             'profile':row['profile'],'CP_class':row['CP_class'],'root_certificate':certificate,
             'global_saddle_established':False}
        if certificate is None:
            out['status']='FLOATING_ROOT_NOT_CERTIFIED';out['exact_rejection_established']=False
        else:
            box=tuple(tuple(map(F,endpoints)) for endpoints in certificate['box'])
            constraints={name:collapsed(poly,profile) for name,poly in necessary_polynomials(data).items()}
            bounds={name:tight_interval(poly,box) for name,poly in constraints.items()}
            failed=sorted(name for name,value in bounds.items() if value[1]<0)
            domain_names=('a','1-a','b','1-b')
            domain_failures=[name for name in domain_names if bounds[name][1]<0]
            angular_inside=all(bounds[name][0]>0 for name in domain_names)
            denominator_positive=(angular_inside and bounds['B'][0]>0 and
                2*profile[3]-profile[2]>0 and 2*profile[2]-profile[3]>0)
            # A mass numerator is a necessary sign only after its denominator
            # is positive.  Domain failure takes priority outside the square.
            necessary_failures=domain_failures if domain_failures else failed
            assert domain_failures or denominator_positive
            out['interval_bounds']={name:list(map(str,value)) for name,value in bounds.items()}
            out['strict_negative_tested_polynomials']=failed
            out['strict_negative_necessary_sources']=necessary_failures
            out['angular_box_strictly_inside_physical_square']=angular_inside
            out['stationarity_mass_denominators_positive_on_box']=denominator_positive
            out['primary_rejection']='ANGULAR_DOMAIN' if domain_failures else 'PHYSICAL_NECESSARY_SIGN'
            out['exact_rejection_established']=bool(necessary_failures)
            out['status']='EXACT_UNIQUE_STATIONARY_ROOT_NECESSARY_SIGN_REJECTED' if necessary_failures else 'EXACT_ROOT_NECESSARY_SIGNS_UNRESOLVED'
            jac=[[interval(derivative(poly,axis),box) for axis in (0,1)] for poly in (ga,gb)]
            determinant=add(multiply(jac[0][0],jac[1][1]),neg(multiply(jac[0][1],jac[1][0])))
            out['gradient_jacobian_interval']=[[list(map(str,v)) for v in jr] for jr in jac]
            out['gradient_jacobian_determinant_interval']=list(map(str,determinant))
        counters[out['status']]=counters.get(out['status'],0)+1
        rows.append(out)
    return {'status':'EXACT_RATIONAL_REVIEW_OF_BOUNDED_NEWTON_DISCOVERIES','rows':rows,'counters':counters,
            'floating_discoveries':len(source['roots']),'elapsed_seconds':time.monotonic()-started,
            'scope':'Only the stored Newton discoveries. A contraction proves an exact unique simultaneous root in its rational box; a strict negative necessary source rejects that entire box. No completeness of the root search or uniform exclusion is inferred.'}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'exact_roots.json')
    args=parser.parse_args();signal.alarm(540);out=run()
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'counters':out['counters'],'elapsed_seconds':out['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
