import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

# 1. replace hypothesis + "Why" paragraph by lemma + proof
i = s.index(r'\begin{hypothesis}[Large-overlap tail]')
j = s.index(r'\begin{proposition}[Linear-host factor moment below the square root')
new = open(sys.argv[2], encoding='utf-8').read()
s = s[:i] + new + '\n' + s[j:]

def rep(a, b, cnt=None):
    global s
    n = s.count(a)
    assert n >= 1, a
    if cnt is not None:
        assert n == cnt, (a, n)
    s = s.replace(a, b)

# 2. conditional titles
rep(r'; conditional on Proposition~\ref{thm:plus-one-recorded} and Hypothesis~\ref{hyp:linear-tail}]', r'; conditional on Proposition~\ref{thm:plus-one-recorded}]', 1)
rep(r'; (conditional on PlusOneV1 and Hypothesis~\ref{hyp:linear-tail})]', r'; (conditional on PlusOneV1)]', 1)
rep(r'thm:linear-below-sqrt, hyp:linear-tail, thm:long-step', r'thm:linear-below-sqrt, thm:long-step', 1)
rep(r'thm:linear-below-sqrt, hyp:linear-tail)]', r'thm:linear-below-sqrt)]', 2)

# 3. proof texts
rep(r'''This bounds the number of configurations of size above \(T\); the ratio average over those
configurations is Hypothesis~\ref{hyp:linear-tail}.''',
    r'''The ratio average over intersections of size above \(T\) is Lemma~\ref{lem:linear-tail}.''', 1)
rep(r'''the rest is Hypothesis~\ref{hyp:linear-tail}.''',
    r'''so this is the truncated expectation; the rest is Lemma~\ref{lem:linear-tail}.''', 2)
rep(r'''given Hypothesis~\ref{hyp:linear-tail}.''', r'''by Lemma~\ref{lem:linear-tail}.''', 2)
rep(r'''This is not yet a bound on the ratio average over those configurations, which is Hypothesis~\ref{hyp:linear-tail}.''',
    r'''The ratio average over those intersections is Lemma~\ref{lem:linear-tail}.''', 1)
rep(r'''Take \(\kappa=32/c\), so the threshold \(T=\kappa L^2\) equals \(4\mu_{\star}\).''',
    r'''Take \(\kappa=\max(32/c,\kappa_0)\) with \(\kappa_0\) from Lemma~\ref{lem:linear-tail}, so the threshold \(T=\kappa L^2\) is at least \(4\mu_{\star}\).''', 1)
open(p, 'w', encoding='utf-8').write(s)
