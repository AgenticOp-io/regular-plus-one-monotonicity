# r87: (R2*) gap 1 -- overlap tail PROVED with explicit constants; r41's "bad event" worry removed

Script: `scripts/r87_overlap_tail.py` (python -I; asserts pass). Nothing edits main.tex.

## Model
n even, L<=sqrt(n)/2, F fixed with max degree <=L (|F|<=nL/2). Steps i=1..L: given history, U_i has max degree <=L,
M_i ~ P(M) ∝ y_i^{|M∩F|} 1{M∩U_i=∅}, y_i in [ymin,ymax] (history-measurable), X_i=|M_i∩F|, T_j=sum_{i<j}X_i (=m_j).
This is the conditional-one-step structure of r41/r36 (the link to the r36 backward recursion is as in r41 §2, not re-derived).

## PROVED
**L1 (switching).** M uniform on PMs of K_n-U, deg(U)<=L', uv∉U: P(uv∈M)<=1/(n-1-4L'). Map M∋uv to M-ux... i.e. choose ordered
(x,y) with xy∈M, ux,vy∉U (>= n-2-4L' choices), M'=M-uv-xy+ux+vy∉uv; M' determines (M,xy). So #(∋)(n-2-4L')<=#(∌)=N-#(∋).
Conditioning on e_1..e_{i-1}∈M leaves a uniform PM of K_{n-2(i-1)}-U', so for a matching S⊂K_n-U, |S|=s:
P(S⊂M)<=(n-2s+1-4L')^{-s}. (Brute force n=10,12, L'=1,2: 94047 instances, all hold.)
**L2 (factorial moments, all k<=n/4).** E C(X,k) <= (nL/2)^k/k! (n-2k+1-4L)^{-k} = λ_k^k/k!, λ_k=nL/(2(n-2k+1-4L)).
Note the (n-2k) factor is kept: this is what makes k up to n/4 harmless (λ_{n/4}≈L, and P(X>=n/4)<=(4eL/n)^{n/4}). It also
removes r41's need for "k>εn super-exponentially small" by a separate argument; here the cutoff k0=⌊n/4⌋ is explicit.
**L3 (tilted truncated mgf).** Y=X1{X<k0}, K1=⌊n/20⌋, u'=y(1+u)-1. Using (1+u')^X=Σu'^kC(X,k), E y^X>=min(1,y^{EX}), EX<=λ_1:
E_y(1+u)^Y <= exp(λ_{K1}[u'^+ + ln^+(1/y)])·(1+R+ρ), R=r^{K1+1}/(1-r), r=e u'^+ λ_{k0}/K1, ρ=ymax^{n/2}λ_{k0}^{k0}/k0!,
and P_y(X>=k0)<=ρ·ymin^{-λ_{K1}}. (λ_{K1}<=0.57L for n>=6e4.)
**T1 (tail).** Tower property over i<j (bound uniform in history): P(T_j>=s) <= L ρ' + (1+R+ρ)^L exp(Lλ_{K1} g(u) - s ln(1+u)), any u>=0,
g=ymax(1+u)-1+ln^+(1/ymin). Numerics of this explicit bound (script, ymin=1/2 or 1, ymax=3, n in {6e4,1e5,1e6,1e8}, L from 1 to sqrt(n)/2):
**E T_j <= 5.30 L^2, E T_j^2 <= 28.19 L^4** (true E T_j≈yL²/2; constants crude), and P(T_j>=CL²)<=e^{-cL²} for C>=~4.5.
(The final integration of the bound is a float grid, not exact arithmetic: NUMERICS-on-a-PROVED-bound. rho,R <e^{-50} asserted.)

## What this changes (the r41 §4 worry)
r41 feared that on the bad event {m>CL²} (prob e^{-cL²}) a crude polynomial bound is not enough when L²≲log n. Resolved:
if the linearisation remainder satisfies, for ALL m<=nL/2 (**Hypothesis R**, not proved),
 |ε_j(m)| <= A L m/n² + B m²/n³ =: ε̄(m),
then ε̄ is increasing, m_j<=T:=T_L, so Σ_j|ε_j| <= L ε̄(T), and ε̄(m)<=c'm with c'=(A+B/2)L/n²·... small, so e^{Lε̄(T)}<=e^{c''T}, c''=(A+B/2)L²/n².
Split at s0=C L²+C'' ln n: on T<=s0, Lε̄<=A L² s0/n²+B L s0²/n³ = O(L⁴/n²+L²ln n/n²+L⁵/n³); on T>s0 the tail e^{aL²-s0 ln2}<=n^{-C''ln2}
beats e^{c''T}. So |ln E e^{Σε_j}| = O(L⁴/n²+L⁵/n³+L²ln n/n²)=o(1) for L=o(√n), **with no truncation-vs-polylog obstruction**.
Gap 1 is therefore reduced to Hypothesis R (a pointwise-in-m remainder bound for ln Z_j; it is a gap-2-type statement about
dependence of the cluster expansion on the overlap F∩U), plus the unchanged link of r41 §2.

## Not done (honest)
- Hypothesis R itself; gaps 3 and 4 untouched (r46: gap 3 is numerically O(L⁴/n²) given second-order γ; r48: k=3 fine).
- Derivation of the cutoff constants s0 (C, C'') written in sketch form only; hand constants, unrefereed.
- Model assumes y_i in [1/2,3]; larger y costs only constants (n0 grows via ρ).
