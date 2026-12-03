# Prints the density hypotheses of every theorem that consumes (R2*) / the peel chain.
import re,sys
t=open('v2/paper/main.tex',encoding='utf-8').read().split('\n')
def show(label,span=8):
    i=next(k for k,l in enumerate(t) if '\label{%s}'%label in l)
    print('--',label,'l.%d'%(i+1)); print('\n'.join(t[i+1:i+1+span]))
for lab in ['thm:long-step','thm:long-from-peel','thm:successive-peel','thm:peel-second-moment-third','cor:peel-flat-third']: show(lab)
# every use of (R2*) / peel-cubic-cancels outside its own statement
print('uses of peel-second-moment-third:',[k+1 for k,l in enumerate(t) if 'thm:peel-second-moment-third' in l])
assert any('\Theta(n)' in l for l in t[352:360]), 'long-step hypothesis changed'
print('OK: long-step needs min(d,n-d,d+L,n-d-L)=Theta(n); chain is "Fix c in (0,1/2]"')
