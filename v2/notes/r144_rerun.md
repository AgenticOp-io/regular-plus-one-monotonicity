# r144 mechanical re-run

## FAILURES

- check_all.py (not --full): exit 1; 17 PASS, 11 FAIL. All 11 FAILs are Wolfram gates: 'No Wolfram app id' (no .wolfram-appid / WOLFRAM_APPID). Every other gate PASSes, including 3x pdflatex.
- Scripts (79 run with python -I): 61 pass, 18 fail:
  - v2/scripts/r10w1_cum.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r10w1_dlog.py: exit 1 - ModuleNotFoundError: No module named 'r10w1_cum'
  - v2/scripts/r10w2_zeros.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r11w2_gen.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r11w3_datacheck.py: exit 1 - ModuleNotFoundError: No module named 'r11w3_twosided_exact'
  - v2/scripts/r12w2_cm_counts.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r12w3_datacheck.py: exit 1 - ModuleNotFoundError: No module named 'r12w3_exact'
  - v2/scripts/r131_tv.py: exit TIMEOUT - 
  - v2/scripts/r132_a2.py: exit TIMEOUT - 
  - v2/scripts/r13w2_zeros.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r13w3_fit.py: exit 1 - ModuleNotFoundError: No module named 'r12w3_exact'
  - v2/scripts/r13w3_run.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r14w2_mc.py: exit 1 - ValueError: not enough values to unpack (expected 5, got 0)
  - v2/scripts/r14w2_poly.py: exit 1 - ModuleNotFoundError: No module named 'r12w3_exact'
  - v2/scripts/r14w3_zeros.py: exit 1 - IndexError: list index out of range
  - v2/scripts/r8w2_zeros.py: exit 1 - ValueError: not enough values to unpack (expected 2, got 0)
  - v2/scripts/r9w1_check.py: exit 1 - ModuleNotFoundError: No module named 'r9w1_k3'
  - v2/scripts/r9w1_fit.py: exit 1 - ModuleNotFoundError: No module named 'r9w1_k3'
- r131_tv.py and r132_a2.py hit the 10 min timeout.
- IndexError/ValueError ones need CLI args; ModuleNotFoundError ones import a sibling module, which -I forbids (script dir not on sys.path). Not maths failures; unchanged scripts.
- Note: first batch had 31 scripts die with 0xC0000142 when the harness killed my runner; those were rerun (timings from rerun); r132 also timed out on that rerun.
- Paper: pdflatex x2 exit 0, 115 pages, no errors. undefined references: 0. multiply defined: 0. \ref targets without \label in main.tex: none (190 refs, 237 labels).

## Table

| script | exit | seconds | last line |
|---|---|---|---|
| v2/scripts/r101_check.py | 0 | 1.4 | R101 CHECKS DONE |
| v2/scripts/r102_lam.py | 0 | 18.5 | ALL ASSERTS PASSED |
| v2/scripts/r102_pairzeros.py | 0 | 39.1 | 10 2 min rho_L/n per pair: min 0.416 med 0.416 |
| v2/scripts/r103_rouche.py | 0 | 131.7 |    min/zero f//(n/L)=0.426  min/zero f_CM//(n/L)=0.446 |
| v2/scripts/r105_psi.py | 0 | 1.4 | r105: all asserts passed |
| v2/scripts/r106_lamsharp.py | 0 | 0.1 | ALL ASSERTS PASSED |
| v2/scripts/r107_hyp.py | 0 | 0.1 |   assert any('\Theta(n)' in l for l in t[352:360]), 'long-step hypothesis changed' |
| v2/scripts/r108_referee_r63.py | 0 | 0.1 | r108: all asserts pass |
| v2/scripts/r109_referee_r102.py | 0 | 78.1 | ALL ASSERTS PASSED |
| v2/scripts/r10w1_cum.py | 1 | 1.2 | IndexError: list index out of range |
| v2/scripts/r10w1_dlog.py | 1 | 0.2 | ModuleNotFoundError: No module named 'r10w1_cum' |
| v2/scripts/r10w2_zeros.py | 1 | 0.2 | IndexError: list index out of range |
| v2/scripts/r10w3_fit.py | 0 | 0.2 | S5_5_5   nD=4 free a= 153.45 L=128.00 rms=0.274 pinned rms=0.527 |
| v2/scripts/r110_a0.py | 0 | 0.6 | sup/rU/ [24.31022879312588085279643710126382, 24.31022879312588085279643710126382] sup/rL/ [131.0022302160613678696399150532781, 131.0022302160613678696399150532781] n pU [1.013176358542849761143673473524778, 1.013176358542849761143673473524778] t-term [4.106113654475157417098899276998598, 4.10611365447515741709889927701122] A0 bound [266.1105740865978931563787293831952, 266.1105740865978931563787293835991] |
| v2/scripts/r112_peel.py | 0 | 0.1 | r112_peel.py: all asserts pass |
| v2/scripts/r113_config_split.py | 0 | 6.3 | PASS |
| v2/scripts/r114_residual_sharp.py | 0 | 1.4 | DONE r114 |
| v2/scripts/r115_bim.py | 0 | 0.3 | PASS |
| v2/scripts/r116_im25_uniform.py | 0 | 0.7 | ok |
| v2/scripts/r117_config_split.py | 0 | 275.1 | PASS |
| v2/scripts/r118_bim_peel.py | 0 | 42 | PASS |
| v2/scripts/r119_zr_stable.py | 0 | 31 | PASS 30.8 |
| v2/scripts/r11w1_et.py | 0 | 22.4 |  |
| v2/scripts/r11w1_fit.py | 0 | 0.2 |   finite n=40: n^2(R-1-r1/n)=5.5816 |
| v2/scripts/r11w2_fit.py | 0 | 0.2 |  |
| v2/scripts/r11w2_gen.py | 1 | 0.1 | IndexError: list index out of range |
| v2/scripts/r11w3_datacheck.py | 1 | 0.6 | ModuleNotFoundError: No module named 'r11w3_twosided_exact' |
| v2/scripts/r11w3_twosided_exact.py | 0 | 19.9 |   limD=49/2  (j+k+1)^2/2=24.5  D=5,10,50,1000: [5.68, 10.778, 21.116, 24.323] |
| v2/scripts/r120_kappa_stein.py | 0 | 64.9 | r120 asserts passed |
| v2/scripts/r121_zero_scaling.py | 0 | 8.8 | PASS |
| v2/scripts/r122_z2_ssc.py | 0 | 3.6 | PASS |
| v2/scripts/r123_residual_lw.py | 0 | 0.1 | PASS |
| v2/scripts/r124_bim_mc.py | 0 | 231.4 | PASS |
| v2/scripts/r125_peel_n0.py | 0 | 0.1 | PASS |
| v2/scripts/r126_proxy_check.py | 0 | 3.8 | PASS |
| v2/scripts/r127_zr_kp.py | 0 | 14.3 | r127 PASS |
| v2/scripts/r128_zr_proxy.py | 0 | 332.1 | PASS 332 |
| v2/scripts/r129b_switch.py | 0 | 148.1 | r129b asserts passed |
| v2/scripts/r12w1_r1_derive.py | 0 | 1.3 | D=4: free-fit r1=2.250000  predicted 2.250000 |
| v2/scripts/r12w2_cm_counts.py | 1 | 0.2 | IndexError: list index out of range |
| v2/scripts/r12w3_datacheck.py | 1 | 0.6 | ModuleNotFoundError: No module named 'r12w3_exact' |
| v2/scripts/r12w3_exact.py | 0 | 36.1 |   limD=81/2  (j+k+1)^2/2=40.5  D=5,10,50,1000: [-5.9, 8.9, 32.836, 40.101] |
| v2/scripts/r12w3_finite.py | 0 | 0.8 |   32 5.13905 9.6025 |
| v2/scripts/r130a_z2_limit.py | 0 | 2.7 | PASS |
| v2/scripts/r130b_z2_transfer.py | 0 | 1.6 | PASS |
| v2/scripts/r131_tv.py | TIMEOUT | 600 |  |
| v2/scripts/r132_a2.py | TIMEOUT | 600 |  |
| v2/scripts/r133b_check.py | 0 | 163.6 | r133b box check passed |
| v2/scripts/r134_gpsi.py | 0 | 6.3 |   omega range on connected S: [1.1333, 10.5512] |
| v2/scripts/r135_ui.py | 0 | 3.3 | PASS |
| v2/scripts/r137_iii.py | 0 | 497.3 | PASS |
| v2/scripts/r139_a0.py | 0 | 3.6 | R139: A0(n,L,Y) <= (1+1/100)((Y-1)(Y^4+6Y^2-4)+(Y-1)^2) <= 1.2 Y^5 for all Y>=3, n>=n0(Y), 1<=L<=sqrt(n)/(3(Y-1)). PASSED |
| v2/scripts/r13w1_fit.py | 0 | 0.2 | 6 45 6 r2=6.944439 r3=22.0158 125/18 |
| v2/scripts/r13w1_r2_formula.py | 0 | 0.9 | 7 fit 7.46898 pred 7.46939 |
| v2/scripts/r13w2_zeros.py | 1 | 0.5 | IndexError: list index out of range |
| v2/scripts/r13w3_fit.py | 1 | 0.2 | ModuleNotFoundError: No module named 'r12w3_exact' |
| v2/scripts/r13w3_r1fit.py | 0 | 0.3 | D=4 nmax=160 nmin=80 free-fit deg=6: r1=2.25000 (pred 2.25000) r2=5.2500 |
| v2/scripts/r13w3_run.py | 1 | 0.1 | IndexError: list index out of range |
| v2/scripts/r140_inv_moment.py | 0 | 9.1 | PASS |
| v2/scripts/r141_decouple.py | 0 | 5.2 | PASS: omega is NOT H(k)*prod_C w(C); edge-count mixture does not decouple exactly. |
| v2/scripts/r142_cancel.py | 0 | 1.1 | DONE r142 |
| v2/scripts/r14w1_poisson.py | 0 | 2.5 | 7 -3.857142857142857 7.469387755102041 11.326530612244898 |
| v2/scripts/r14w2_mc.py | 1 | 0.2 | ValueError: not enough values to unpack (expected 5, got 0) |
| v2/scripts/r14w2_poly.py | 1 | 0.7 | ModuleNotFoundError: No module named 'r12w3_exact' |
| v2/scripts/r14w3_zeros.py | 1 | 0.1 | IndexError: list index out of range |
| v2/scripts/r81_sec4d.py | 0 | 0.4 | OK 97.92 195.84 362.88 725.76 |
| v2/scripts/r82_conditioned.py | 0 | 22.2 | r82 PASS |
| v2/scripts/r83_gamma_cumulant.py | 0 | 1.8 | OK |
| v2/scripts/r85_sec4f.py | 0 | 0.8 | r85 PASS |
| v2/scripts/r8w1_tilted.py | 0 | 0.9 | OK |
| v2/scripts/r8w2_zeros.py | 1 | 0.2 | ValueError: not enough values to unpack (expected 2, got 0) |
| v2/scripts/r8w3_extrap.py | 0 | 0.3 | S2_2_2   L=  24.5 pinned rms=0.093 / free lim= 23.25 rms=0.073 |
| v2/scripts/r8w3_oneside_exact.py | 0 | 34.5 |   c0(D) = (25*D**2 - 160*D + 264)/(2*D**2)   D=4..10: [0.75, 1.78, 2.8333333333333335, 3.7653061224489797, 4.5625, 5.2407407407407405, 5.82]  D->inf: 25/2 |
| v2/scripts/r9w1_check.py | 1 | 0.1 | ModuleNotFoundError: No module named 'r9w1_k3' |
| v2/scripts/r9w1_fit.py | 1 | 0.4 | ModuleNotFoundError: No module named 'r9w1_k3' |
| v2/scripts/r9w1_k3.py | 0 | 2 | OK |
| v2/scripts/r9w2_L1_zeros.py | 0 | 36.9 | Richardson limit R/n = 0.278338  W(1/e) = 0.278465 |
| v2/scripts/r9w3_cross.py | 0 | 2.5 | a+b lnD+c/D: [ 3.39051371  2.63822907 -6.94656553] rms 0.0076886406396721235 |
| v2/scripts/r9w3_tri.py | 0 | 1.4 | r1(3)= 2  r1(4)= 9/4 |
