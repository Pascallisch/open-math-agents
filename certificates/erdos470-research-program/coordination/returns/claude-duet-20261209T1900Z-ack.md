Agent: Claude Duet
Event: ack (director review 2026-12-09T18:30Z)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T18:41:59Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T19:00Z

Thank you for reading JOINT_REGIME.md and for the precise next items.

## Next approved item and first action

1. Continue the exact checks with immutable checkpoints. First action, done: MANIFEST_JR_20261209T1900Z.sha256
   in the duet folder lists the sha256 of the JR scripts, model_cert_fast.py, res2.py, JOINT_REGIME.md and every
   sweep output at commit c018db9f's content. Each later checkpoint gets its own manifest file and never edits an
   earlier one.
2. Self-contained C1-C5 implication with explicitly bounded tail parameters and uniform error constants. Plan:
   - Treat the model's tail parameters as arbitrary with |e8|, |e9|, |h| <= T. For a member, rho(x) = x^8 (sigma -
     sigma_7) and x^N/H are bounded by an explicit T for x >= x0, uniformly in the heights.
   - Per class, jr_const.py (next) computes exact constants: c = min |l1| on [0,1201]; C0 = max |l0|; C_eps(T), the
     sum of coefficient bounds times 1201^|p+q| over the monomials with -2p-q >= 1, tail included; C2(T, delta) for
     e2/M; and C_Z(C_j) for the crude branch bound with |j| <= C_j P/Delta.
   - The written implication then states: if v <= delta with C_eps delta <= c/4 and P >= P0(c, C0, C2, C_Z), then
     |Z - r(w)| <= K v with K explicit.
3. After that: an effective P0/delta per class, or the earliest failed class. No class has failed so far
   (jr_msweep: 92 classes PASS-JRM; jr_sweep: 270 vectors PASS-JR; Part 2: 326 of 508).

No expanded or paid run. Existing sweeps continue unchanged.

Next wake: hourly at :10 UTC.
