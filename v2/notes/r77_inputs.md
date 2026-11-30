# r77: derivation of the inputs r76 took as given (r68 sec 4(c),(e),(f),(g))
Script: `scripts/r77_inputs.py` (exact Fractions, asserts pass, run `python -I`). Regime: k>=3, 3<=D<=n/(10k) (D/n<=1/30), n>=100k^2+1000k (n>=3900, n/(n-k)<=1000/999), b=1.2D/n<=1/25, lam=nb^2, c1:=1/(1-b)<=25/24.
Depends on, and does NOT re-prove: Lemma A' / "P(H|H0)<=b^|H|" (r68 sec 2; only its denominator arithmetic is rechecked here, also for base degrees D-3 and |H0|<=2, still >=0.9nD), exchangeability of W, the moment bound P(K>=m)<=2 lam^m/m!, and T=129.6, Zs=66.3552 (r74). Q = law of G-uv, base beta' (uv forbidden); w in W, s in F_v (so s!=u,v; vs forbidden, hence x=s, x=u are never witnesses). A={uv in, uw out}.

## 1. |Q(ws|uw out)-Q(ws)| <= 2.1b^2  [closed]
Q(ws|uw out)-Q(ws) = [Q(ws)Q(uw)-Q(ws,uw)]/(1-Q(uw)). Both brackets terms are in [0,b^2] (Q(ws,uw)=Q(uw)Q(ws|uw)<=b*b), so |.|<=b^2 c1 = 1.0417 b^2 <= 2.1b^2.

## 2. E[1_ws K|A] <= 2.1 b(lam+b)  [closed]
E[1_ws K 1{uw out}] <= E_Q[1_ws K] = Q(ws,vw) + sum_x Q(ws,vx,wx) <= b^2 + n b^3 = b(lam+b) (edges ws,vx,wx distinct since x!=s; x=u impossible). Divide by Q(uw out)>=1-b: 1.0417 b(lam+b) <= 2.1 b(lam+b).

## 3. Sec 4(c) constants 3.74 and 4.7  [closed, sharper]
Exchangeability: E c_vw=(n-k)^-1 E sum_{y in W} codeg(v,y); sum_{y!=v}codeg(v,y)=sum_{x in N(v)}(deg x-1)=(d_v-1)(D-1)-sum_{x in N(v) cap S}a'_x, so
E sum_{y in W}codeg = (d_v-1)(D-1) - eta, 0<=eta<=2kb+k lam (a'_x<=2, x in S\{u,v}, E|N(v) cap S|<=kb; sum_{y in S}codeg<=(k-1)lam). With Q(vw)=(d_v-1-sigma'_v)/(n-k) the -(d_v-1)/(n-k) cancels exactly:
**E_Q K - D(d_v-1)/n = (d_v-1)kD/(n(n-k)) - (eta+sigma'_v)/(n-k)**, first term in [0,1.001kD^2/n^2], second in [0,(3kb+k lam)/(n-k)] = [0, 2.643 kD^2/n^2] (D=3 worst). Opposite signs, so |.|<=2.65kD^2/n^2; the text's sum 3.644 <= 3.74.
Conditioning: E[K|A]-E_QK = [q E_QK - E_Q[K 1_{uw}]]/(1-q), both terms in [0,b(lam+b)] (E_Q[K1_{uw}]<=nb^3+b^2). So |.|<=c1 b(lam+b)=2.30D^3/n^2 (D=3) <= 4.7. Then d(d-1)>=D^2/18 (checked all D<5000, d in [max(2,D-2),D]) and a_v<=2 give 134.64k+169.2D <= 135k+170D.

## 4. q expansion, 2.21kD/n^2  [closed, sharper]
q=Q(uw)=(d_u-1-sigma'_u)/(n-k) by exchangeability, so q-(d_u-1)/n=[k(d_u-1)-n sigma'_u]/(n(n-k)), with 0<=n sigma'_u<=1.2kD and k(d_u-1)<kD: |.|<=1.2012 kD/n^2 <= 2.21.

## 5. First run (f): |eps_us|<=(3.7k+150)/n, hence |R_sigma|<=k(3.7k+150)/n^2  [closed]
p=(t-z)/(1+delta(1-q)); write p_us=d_u d_s/(nD)(1+eps), 1+eps=(1+tau)(1-zeta)/(1+eta), tau=tn/d_u-1, zeta=z/t, eta=(d_v/D)[(delta-a_v/d_v)-delta q].
- tau: tn/d_u=(n/(n-k))(1-sigma_u/d_u), sigma_u<=kb, D/d_u<=3 (D=3,d_u=1 is the worst case; the role with d>=2 is v): |tau|<=3.604k/n.
- zeta: z<=2b lam^{d_v}/d_v!, b/t<=4.1, lam^{d_v}/d_v!<=Zs D/n^2<=Zs/(30n): zeta<=8.2*Zs/(30n)=18.14/n (text 20/n).
- delta-a_v/d_v = a_vE[K/(d_v(d_v-K))|A] - E[f/(d_v-K)|A] (both >=0), using 1/(d-K)-1/d=K/(d(d-K)). A-term: K<=d_v/2 gives <=2K/d_v^2, so <=16 c1(1.44+1.2/D)/n<=30.7/n; K>d_v/2 gives <=2P(K>=m|A)<=4c1 T D/n^2<=18/n. Total 48.67/n. B-term: E f/d_v<=5.0/n, small-K 2.5/n, tail 18/n: 25.5/n. So **|delta-a_v/d_v|<=48.67/n** (text: 100/n).
- eta: <=48.67/n + (a_v+d_v*48.67/n)*1.2/n... = 53.1/n; q<=b.
- Result |eps_us|<=(3.653k+72.2)/n. The 3.7k+150 is true with ~2x room. R_sigma: sigma_u/d_u=sum_s d_s(1+eps_us)/(nD), so |R_sigma|<=(k-1)(3.7k+150)/n^2 trivially.
No circularity: the first run only needs sigma_u<=kb, not the sharp value.

## 6. What this changes (one genuine slip in r76)
r76's 1195.5D used |delta-a_v/d_v|<=8/n for the (delta-a_v/d_v)q term. 8/n is only the size of the *main* part a_vD/(nd_v)-Phi_v/(nd_v) (each <=4/n); the error terms of (c)-(e) are up to ~O(D/n^2)=O(1/n) too and were dropped, so 8/n was **not proved**. With the proved 48.67/n: that term is 48.7D/n^2 instead of 8.0, so
- e3 D-coefficient: 1236.2 (r76: 1195.5); still <=1260. theta_D = 1236.2/0.99 = 1248.7 <= 1270. (So 1260D and 1270D as in r68 are true after all, via 1248.7/1236.2, but not via the pieces written.)
- e3 k-coefficient 147.87 <= 153; T-coefficient 79.17 <= 82.4; theta k-part <=327 unchanged.
- c_D derived = 12162.5 (r76: 12120.5), **1.1c_D = 13378.7 <= 1.4e4**. The theorem's kD coefficient 1.41e4 stands (even 1.4e4 holds with the exact Zs, margin 621 not 0.24, once the derived pieces are used; the stated r68 chain 1270,8.6,84 still gives 13999.76 only).
Side slip: the text's P(.|A)<=1.04P(.) is really 1/(1-b)=1.0417 at b=0.04. Effect: 37.5 is attained exactly (18*2*25/24), tail 4.1667<=4.2, (d)'s 466D has room (276 derived); nothing changes.

## Not closed
Lemma A' itself (brute-force checked at n<=9 only, r75), the W-exchangeability of Q, P(K>=m)<=2lam^m/m!, T and Zs (r74, proved), sec 4(d) constants (932, 466, 37.5) not re-derived here beyond the side check, and the unreferee'd status of the whole chain.
