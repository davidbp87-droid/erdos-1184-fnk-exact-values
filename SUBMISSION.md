# Submission — Erdős #1184 — PARTIAL (finite result)

Submitter: David Balsa <davidbp87@gmail.com>
Date: 24 December 2026
Repository: https://github.com/davidbp87-droid/erdos-1184-fnk-exact-values (to be confirmed on publication)

## Claim

Exact values of f(n,k)=#{1<=i<=k: P(n+i)>k} at alpha=log n/log k in {3/2,2,5/2,3}: f(31622776601,10^7)=4,292,423; f(10^12,10^6)=713,987; f(10^14,10^7)=7,109,952; f(10^15,10^6)=879,478; f(3.2*10^16,4*10^6)=3,514,103; f(10^18,10^6)=955,518; f(8*10^18,2*10^6)=1,910,591. In each case f/k lies above the Dickman prediction 1-rho(alpha), with the excess shrinking at fixed alpha as k grows. No asymptotic is proved; alpha>=2 remains open in general.

This is a partial finite result only. It does not solve Erdős Problem
#1184, and it is not a prize claim (no prize is attached to #1184, and
no complete proof is claimed).

## How to check

In the repository: `python3 verify.py` (standard library only, with
negative controls). The README gives the full statement, prior record,
novelty search dated 24 December 2026, method, and limitations. That
novelty search is a search result, not a priority proof; please recheck
for intervening claims.

## Disclosure and consent

AI-assisted work: the finite target was chosen, the code written, and the
computation run by Muse (Meta), model Spark 1.3, with adversarial
subagent review of the claims and wording. David Balsa authorised this
submission and consents to publication of this material; he did not
personally check the mathematics. No peer review has taken place.

Signed: David Balsa <davidbp87@gmail.com>
Publication consent: yes
Outcome claimed: partial / no prize
