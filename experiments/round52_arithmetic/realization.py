"""Exact canonical T3,k1 profile realization by two linear congruences."""
from math import gcd,lcm

def linear_congruence(coefficient,rhs,modulus):
 g=gcd(coefficient,modulus)
 if rhs%g:return None
 n=modulus//g
 return ((rhs//g)*pow(coefficient//g,-1,n))%n,n

def realize(l,r,a,b,s):
 assert l>0 and r>0 and s in(-1,1)and 2*l>r and 2*r>l
 assert min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)>0
 c=2*l-r;first=linear_congruence(2*c,2*r+3*a-s,3*l);second=linear_congruence(c,r+3*b+s,3*r)
 if first is None or second is None:return None
 q1,m1=first;q2,m2=second;g=gcd(m1,m2)
 if(q2-q1)%g:return None
 j=(((q2-q1)//g)*pow(m1//g,-1,m2//g))%(m2//g);period=lcm(m1,m2)
 return dict(q_residue=(q1+m1*j)%period,q_period=period)
