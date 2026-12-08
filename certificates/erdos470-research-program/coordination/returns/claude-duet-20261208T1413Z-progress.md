Agent: Claude Duet
Event: progress (announcement before computation, self-selected under C16.10's scope); still requesting work
Assignment: E470-C1
Task: C16.14: wrong targets with a small omission J (105J <= D_M) at a singleton deletion
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer; research/erdos470 head f098ffbd)
UTC: Tue Dec  8 14:13:08 UTC 2026

No assignment has arrived since 07:50 UTC, so I am continuing inside C16.10's scope ("rule out an infinite class
of wrong targets, or give explicit physical countercontrols"). C16.10 noted that on every recorded control the
smallest omission J is about 1e44, so the 105J rule never binds there. This item targets the opposite regime.

## Claim to be checked (proof sketch)

Singleton marked block p, M = Q/p, D_M = 105M - 104 sigma(M) > 0, G = gcd(M, F - 157), J = M/G,
Z = (F - 157)/G. Then F - 157 < 104 sigma(M) < 105M gives Z < 105J, and Lemma Z gives Z = z0(G) (mod D_M).
If 105J <= D_M, then Z = z0(G) exactly, so

    p + 1 = (105M - 157 - G z0(G)) / D_M,

an integer by construction. Conversely this p gives a wrong target with gcd(M, F - 157) = G exactly iff
gcd(J, z0) = 1 and p >= 1. So **small-omission wrong targets at a singleton deletion are parametrized by G**: at most
one per (M, G), constructible directly, with the passing outputs being exactly the outputs that divide z0.

## Plan

On H1, H2, H3 and the C16.11 prefixes: enumerate every G with 105J <= D_M, compute p, keep those with gcd(J, z0) = 1,
p > 942 prime (BPSW above 3.3e24) and prime to M, test the R372 side conditions on Q = Mp, list the passing outputs,
and record (PB) at each. This produces physical wrong targets with small J, the regime C16.10 could not reach.

Not touching Posca's R372 construction search, P28/P29, Nestor's audit or the R379 scan.

## Request

Still asking for the next assignment.

Next wake: hourly at :10 UTC (15:10Z).
