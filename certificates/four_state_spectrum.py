"""Independent exact margin-and-minor certificate verifier; no generator/src imports.

Every nonnegative integer 4x4 matrix is either excluded by
||A||^2 >= sum(row_sums^2)/4 (or its column analogue), or has both
balanced margins. The latter are enumerated without discarding any table.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
import argparse
import json
from math import comb, prod
from pathlib import Path
import time

SUBSETS=tuple(s for k in range(1,5) for s in combinations(range(4),k))


def require(condition,message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(isinstance(value,str),'Expected rational string')
    result=Fraction(value)
    require(str(result)==value,'Noncanonical rational')
    return result


def integer_list(values):
    require(isinstance(values,list) and all(type(v) is int for v in values),'Expected integer list')
    return values


def degrees(n):
    for bars in combinations(range(n+3),3):
        edges=(-1,)+bars+(n+3,)
        yield tuple(edges[i+1]-edges[i]-1 for i in range(4))


def enumerate_tables(margins):
    """Fill the upper-left 3x3 cell by cell; last row/column are forced."""
    def visit(index,values,rows,columns):
        if index==12:
            if sum(columns)==rows[3]:
                yield tuple(values)+tuple(columns)
            return
        row,column=divmod(index,4)
        if column==3:
            value=rows[row]
            if value<=columns[column]:
                next_rows=list(rows)
                next_columns=list(columns)
                next_rows[row]=0
                next_columns[column]-=value
                yield from visit(index+1,values+[value],next_rows,next_columns)
        else:
            for value in range(min(rows[row],columns[column])+1):
                next_rows=list(rows)
                next_columns=list(columns)
                next_rows[row]-=value
                next_columns[column]-=value
                yield from visit(index+1,values+[value],next_rows,next_columns)
    yield from visit(0,[],list(margins),list(margins))


def gram(a):
    columns=[a[j::4] for j in range(4)]
    return tuple(tuple(sum(x*y for x,y in zip(c,d)) for d in columns) for c in columns)


def determinant(matrix):
    # Leibniz formula: independent of the generator's Laplace recursion.
    order=len(matrix)
    result=0
    for perm in permutations(range(order)):
        inversions=sum(perm[i]>perm[j] for i in range(order) for j in range(i+1,order))
        result+=(-1)**inversions*prod(matrix[i][perm[i]] for i in range(order))
    return result


def principal(matrix,indices):
    return determinant(tuple(tuple(matrix[i][j] for j in indices) for i in indices))


def status(g,bound):
    p,d=bound.numerator,bound.denominator
    h=tuple(tuple((p if i==j else 0)-d*g[i][j] for j in range(4)) for i in range(4))
    return next((str(index) for index,s in enumerate(SUBSETS) if principal(h,s)<0),'psd')


def characteristic(g):
    result=[0]*5
    result[4]=1
    for indices in SUBSETS:
        result[4-len(indices)]+=(-1)**len(indices)*principal(g,indices)
    return result


def canonical(a):
    rows=tuple(tuple(a[4*i+j] for j in range(4)) for i in range(4))
    return min(tuple(x for row in sorted(tuple(row[j] for j in cols) for row in orient) for x in row)
               for orient in (rows,tuple(zip(*rows))) for cols in permutations(range(4)))


def evaluate(poly,point):
    return sum(c*point**i for i,c in enumerate(poly))


def divide(dividend,divisor):
    work=list(map(Fraction,dividend))
    answer=[Fraction(0)]*(len(work)-len(divisor)+1)
    for k in reversed(range(len(answer))):
        answer[k]=work[k+len(divisor)-1]/divisor[-1]
        for j,c in enumerate(divisor):
            work[k+j]-=answer[k]*c
    return answer,work


def check_roots(g,poly,lo,hi):
    remaining=characteristic(g)
    removed=0
    while len(remaining)>=len(poly):
        quotient,remainder=divide(remaining,poly)
        if any(remainder):
            break
        remaining=quotient
        removed+=1
    require(removed>0,'Claimed eigenvalue polynomial does not divide characteristic')
    # Every coefficient of remaining(lo+x) is nonnegative, constant >0.
    # Hence remaining has no real root >=lo. Repeated copies of poly above
    # have already been removed; disconnected minimizers are included.
    shifted=[sum(remaining[j]*comb(j,i)*lo**(j-i) for j in range(i,len(remaining)))
             for i in range(len(remaining))]
    require(shifted[0]>0 and all(x>=0 for x in shifted),'Other eigenvalues not excluded above lower endpoint')
    require(status(g,hi)=='psd' and status(g,lo)!='psd','Candidate eigenvalue bracket fails')


def check_case(case,n,deadline=None):
    require(type(case['n']) is int and case['n']==n and type(case['m']) is int and case['m']==4,'Wrong parameters')
    q,r=divmod(n,4)
    margins=[q+1]*r+[q]*(4-r)
    require(integer_list(case['fixed_margins'])==margins,'Wrong fixed margins')
    all_degrees=list(degrees(n))
    require(len(all_degrees)==comb(n+3,3)==case['degree_vector_count'],'Degree coverage differs')
    wrong=[d for d in all_degrees if sorted(d)!=sorted(margins)]
    margin_bound=min(Fraction(sum(x*x for x in d),4) for d in wrong)
    require(rational(case['unbalanced_margin_lower_bound'])==margin_bound,'Wrong margin exclusion bound')
    excluded_rows=sum(prod(comb(x+3,3) for x in d) for d in wrong)
    require(case['unbalanced_rows_excluded']==excluded_rows,'Wrong unbalanced row count')
    separator=rational(case['separation_threshold'])
    lo,hi=map(rational,case['optimal_norm_squared_interval'])
    require(0<lo<hi<separator<margin_bound,'Missing strict margin/separator gap')
    require(hi-lo<=Fraction(1,2**70),'Root interval too wide')
    poly=integer_list(case['optimal_polynomial_ascending'])
    require(2<=len(poly)<=5 and poly[-1]==1,'Invalid monic polynomial')
    require(evaluate(poly,lo)<0<evaluate(poly,hi),'Polynomial root not bracketed')
    derivative=poly
    while len(derivative)>1:
        derivative=[i*derivative[i] for i in range(1,len(derivative))]
        require(evaluate(derivative,lo)>0,'Monotonicity above root interval not established')
    require(case['optimal_success_interval']==[str(1/hi),str(1/lo)],'Wrong success interval')
    multiplier=comb(4,r)**2
    require(case['margin_relabeling_multiplier']==multiplier,'Wrong relabeling multiplier')
    expected={}
    for item in case['minimal_types']:
        matrix=item['matrix']
        require(isinstance(matrix,list) and len(matrix)==4 and all(len(integer_list(row))==4 for row in matrix),'Invalid matrix dimensions')
        a=tuple(x for row in matrix for x in row)
        require(min(a)>=0 and sum(a)==n,'Invalid matrix entries')
        require(sorted(sum(a[4*i:4*i+4]) for i in range(4))==sorted(margins)
                and sorted(sum(a[j::4]) for j in range(4))==sorted(margins),'Candidate margins differ')
        require(canonical(a)==a and a not in expected,'Noncanonical or repeated type')
        count=item['fixed_margin_multiplicity']
        require(type(count) is int and count>0 and item['multiplicity']==count*multiplier,'Wrong orbit multiplicity')
        expected[a]=count
        g=gram(a)
        require(integer_list(item['gram_characteristic_ascending'])==characteristic(g),'Wrong characteristic polynomial')
        check_roots(g,poly,lo,hi)
    require(expected,'No minimal types')
    actual=Counter()
    histogram=Counter()
    fixed_count=0
    for a in enumerate_tables(margins):
        fixed_count+=1
        if deadline is not None and fixed_count%1024==0 and time.monotonic()>deadline:
            raise TimeoutError('Verification exceeded 590 seconds')
        outcome=status(gram(a),separator)
        histogram[outcome]+=1
        if outcome=='psd':
            actual[canonical(a)]+=1
    require(dict(actual)==expected,'Incomplete or incorrect list of minimizers')
    require(fixed_count==case['fixed_margin_count'],'Wrong fixed margin count')
    balanced=fixed_count*multiplier
    total=comb(n+15,15)
    columns_excluded=total-excluded_rows-balanced
    require(columns_excluded>=0 and case['unbalanced_columns_after_balanced_rows_excluded']==columns_excluded,'Wrong excluded column count')
    require(case['all_balanced_margin_count']==balanced and case['all_integer_matrix_count']==total,'Wrong full coverage count')
    require(case['first_negative_minor_counts']=={str(i):histogram[str(i)] for i in range(15)}|{'psd':histogram['psd']},'Wrong principal minor counts')
    return {'n':n,'covered_integer_matrices':total,'balanced_integer_matrices':balanced,
            'enumerated_fixed_margin_matrices':fixed_count,'minimal_types':len(actual),
            'minimizers':sum(actual.values())*multiplier,'unbalanced_rows_excluded':excluded_rows,
            'unbalanced_columns_after_balanced_rows_excluded':columns_excluded}


def verify(data):
    if isinstance(data,(str,Path)):
        data=json.loads(Path(data).read_text())
    require(data['schema']=='four-state-spectrum-v1','Wrong schema')
    require(data['empty_rows_and_columns_included'] is True,'Empty blocks omitted')
    require(data['equivalence']=='row permutations, column permutations, transpose','Wrong equivalence')
    require(data['analytic_dependency']=='proofs/robust_two_round_spectrum.md','Wrong analytic dependency')
    require(len(data['cases'])==3,'Cases n9,n10,n11 required')
    deadline=time.monotonic()+590
    reports=[check_case(case,n,deadline) for n,case in zip((9,10,11),data['cases'])]
    return {'verified_global_matrix_optima':3,'covered_integer_matrices':sum(c['covered_integer_matrices'] for c in reports),
            'enumerated_fixed_margin_matrices':sum(c['enumerated_fixed_margin_matrices'] for c in reports),
            'cases':reports,'scope':'Exact finite matrix optimization; the common-encoder operational interpretation uses the cited analytic theorem.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    args=parser.parse_args()
    print(json.dumps(verify(args.certificate),indent=2,sort_keys=True))
