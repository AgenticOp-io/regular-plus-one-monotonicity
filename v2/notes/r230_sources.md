# r230: source checks for the five open citations

Scope: the five cited sources still unread after r224. main.tex and program.tex were not edited.

Method: the paper's citation sites were found by grep of v2/paper/main.tex (line numbers below). Web search for accessible copies, then fetches. No source statement was checked in this round, so no source is marked proved.

## Access log

| Source | Copy tried | Result |
|---|---|---|
| Wormald99 (Surveys in Combinatorics 1999, pp. 239-298) | Williams College handout PDF (web.williams.edu/.../Womald_ModelsRandomGraphs.pdf) | HTTP 403; no text retrieved. Publisher page (Cambridge, doi 10.1017/CBO9780511721335.010) lists accessibility as unknown; not fetched. |
| Janson95 (CPC 4 (1995) 369-405) | Cambridge resolve page | Listed as "temporarily unavailable"; no PDF found in search. |
| RW94 (Robinson-Wormald, RSA 5 (1994) 363-374) | Monash research page (metadata only); DOI 10.1002/rsa.3240050209 not fetched | No full text. |
| RW94 (possible substitute) | users.monash.edu.au/~nwormald/papers/hamedges.pdf | This is NOT RW94. First page: Robinson and Wormald, "Hamilton Cycles Containing Randomly Selected Edges in Random Regular Graphs", a 2001 preprint of RSA 19 (2001) 128-147. Its abstract says the RW94 result (almost all d-regular graphs, d>=3, are Hamiltonian) was proved "in previous papers". It is not used as a source for RW94 statements. |
| Hoeffding63 (JASA 58 (1963) 13-30) | JSTOR 2282952 / DOI 10.1080/01621459.1963.10500830 | Paywalled; no free copy found. Bentkus (arXiv math/0410159) restates Hoeffding's inequalities but is not the source. |
| Penrose (tree-graph bound) | none | No accessible copy located. Not in the bibliography (see mismatch 1). |

## Per source

### Penrose (tree-graph inequality)

- Cited statements: none by number. The use is quoted in the text: the "Penrose tree bound" for the colouring count, `|phi^T| <= #trees` (main.tex around lines 232-236, 6492, 6512-6519, 6553). The text calls it "one quoted standard input".
- Paper's use: the bound on the cluster expansion for the colouring count, and Penrose bounds on Phi', Phi'' in the gap-2 chain.
- Source check: NOT DONE. No copy.
- Mismatch 1: Penrose has no `\bibitem` in main.tex and no `\cite` at any of the nine sites. Penrose appears only as text. r108_referee_r63.md gives the reference as "Penrose 1967; Friedli-Velenik Ch. 5". Neither is in the bibliography. These should be added to the bibliography by the author, which was not done here.

### Janson95

- Cited: main.tex line 8175: `\cite{Janson95}` for the small subgraph conditioning second-moment hypothesis, with `\cite[Theorem~4.1]{Wormald99}`. Also line 233 (Janson~\cite{Janson95} in the r224 Tools note).
- Paper's use: the second-moment hypothesis of SSC gives the law of Z/EZ on the pairing and, on the event X_1 = X_2 = 0, on the uniform simple graph.
- Source check: NOT DONE. No copy.
- Mismatch: none established. The paper cites Janson95 as the SSC theorem source, and Wormald99 Theorem 4.1 for the same claim. Which of the two states the law on the simple graph is unverified.

### Wormald99

- Cited statements:
  - Theorem 2.19 (main.tex 3636): "The proof of Thm 2.19 applies verbatim to a uniform pairing of any point set", used for a concentration bound on T_{F_2}/(2M) with variance s^2 = O(L^5/(D^2 n)).
  - Theorem 4.1 (main.tex 233, 8175): SSC, giving the law of Z/EZ.
  - Section 2 (main.tex 8160): joint Poisson limit of the k-cycle counts X_k of the pairing.
- Paper's use: Thm 2.19 is extended by inspection ("applies verbatim"), not cited as stated. Thm 4.1 is applied directly.
- Source check: NOT DONE. The only free copy returned 403.
- Mismatches to check once the text is available: (i) whether Thm 2.19 is stated for a uniform pairing of a point set or only for a configuration model with fixed degrees; (ii) whether Thm 4.1's second-moment hypothesis is the factorial-moment ratio form the paper uses in lem:factor-config; (iii) whether the joint Poisson statement for k-cycles is in Section 2 and under what degree conditions (the paper's D is fixed).

### Hoeffding63

- Cited: main.tex 3366-3367: "By Hoeffding's comparison of sampling without and with replacement, the cumulant generating function of h is at most that of Bin(L,p)"; also 3382.
- Paper's use: the cgf comparison of hypergeometric-type sums with binomial sums (Hoeffding's Theorem 4 in the 1963 paper, as commonly quoted).
- Source check: NOT DONE. No free copy.
- Mismatch: none established. The paper's statement is the usual one, but the theorem number is not given in the paper, and the statement is not checked against the 1963 text.

### RW94

- Cited: main.tex 230 (remark "RW94 was not read"), 4148 ("for constant D it is also [Theorem~1]{RW94}"), 4224 (Hamiltonicity of C, with CFR02, KSVW01).
- Paper's use: the Hamiltonicity of regular graphs for constant D. The paper says RW94 is redundant given CFR02 at 4224 and that RW94 Thm 1 is the constant-D case at 4148.
- Source check: NOT DONE. No full text of RW94 reachable (see access log). The Monash file that looked like it was RW94 is RW01 and is not used.
- Mismatch: the paper cites "Theorem~1" of RW94, and the number could not be checked.

## Summary

- Checked against source: none of the five.
- Partial in every case; what is missing is listed per source above.
- The one defect found without a source: Penrose is cited only in text, with no bibliography entry.
