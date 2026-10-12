# Public mathematics review: Bernstein certificates with boundary zeros

Use deep mathematical reasoning. This is a standalone problem about classical
public polynomial positivity. It contains no private project data or attachments.
You have no browsing or local file tools: do not claim to have inspected sources.
Answer in French, formulas and pseudocode may be English.

Public primary reference inspected by the requester:
Christoffer Sloth (2017), Nonnegative Polynomial with no Certificate of
Nonnegativity in the Simplicial Bernstein Basis, arXiv:1710.05735v1,
https://arxiv.org/html/1710.05735 (Theorem1, Section3, AppendixA).

On the triangle x>=0,y>=0,x+y<=1, consider the polynomial from Section3:
 P(x,y)=21x^4+24x^3y-36x^3+18x^2y^2-24x^2y+18x^2+12xy^3-12xy^2+30y^4.
It has quadratic-monomial vector v=(x,x^2,xy,y^2) and rational Gram matrix
 M=[[18,-18,-12,-6],[-18,21,12,0],[-12,12,18,6],[-6,0,6,30]].
The public paper addresses subdivisions using triangular Bernstein bases.

Please solve and carefully distinguish the following four tasks.

1. Give an exact rational LDL or other elementary proof M is positive definite,
verify P=v^T M v, and prove its only zero on the triangle is the origin.

2. Prove or refute the stronger statement: no finite nondegenerate straight
triangulation of the triangle can give all nonnegative Bernstein coefficients
on all cells, EVEN IF each cell is allowed an independently chosen degree
>=4. A boundary-adjacent cell containing (0,0), a point (0,h) with h>0, and
a third vertex (u,v) with u>0 is unavoidable. In that cell write x=u*s,
y=v*s+h*t. Derive explicitly, for every degree n>=4, the coefficient with
barycentric index (n-3,1,2). Explain whether lower-degree terms, degree
elevation or subdivision affect its sign. Justify the unavoidable cell
geometrically rather than assuming it. State the actual quantifiers and
which part is your inference beyond the primary reference.

3. Establish a usable sufficient replacement. For a rational simplex with
barycentric lambda_i and independent interval variables z in[0,1]^k, suppose
P=lambda^gamma * product_j z_j^a_j(1-z_j)^b_j * Q, with nonnegative integer
exponents, Q a rational polynomial strictly positive on the CLOSED product
domain. Does finite tensor/simplex Bernstein degree elevation always yield
nonnegative coefficients for P, with strict positivity exactly off the
prescribed zero faces? Give a self-contained proof, an explicit relation
between coefficients of Q and P, and a rational finite verification procedure.
If the factorization or strict closed-domain hypothesis is indispensable,
explain exactly why. A qualitative existence theorem is enough; do not
fabricate numerical universal degree bounds.

4. For arbitrary already nonnegative tensor/simplex Bernstein coefficients,
characterize the zero set on the simplex times the OPEN interval cube
using faces and supports of positive coefficients. Give a precise necessary
and sufficient face criterion, including lower-dimensional profile faces.
Then determine whether positivity only on the relative interior is sufficient
for finite certificates under degree elevation and finite subdivision; use
the polynomial above if appropriate.

No claim of novelty is requested. Do not assert that computational failure
implies nonexistence, that positive interior implies positive on closure,
or that a finite set of sample points proves uniform positivity. Flag any
source attribution you cannot independently verify. Return complete proofs
and implementation-ready exact identities, with a compact conclusion on
when a Bernstein search can or cannot be expected to terminate.
