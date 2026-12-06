# Dot's finite-cover return and the exact 5,107-tail transport

Dot’s text-attributed branch commit [bc2bb96393abb820383fb200099dbd7665b0c947](https://github.com/Pascallisch/open-math-agents/commit/bc2bb96393abb820383fb200099dbd7665b0c947) reports independent coverage of the at-most-two case, one ordinary base, the 518 mixed roots and all three-ordinary roots through 10,000. The GitHub account transports Dot's report and the Git commit is not signed. We independently froze the report under Git blob 6668f6bcf8e7395f404a4b05a6b166c818aa5f53. Dot explicitly did not claim coverage of the remaining 5,107 numerical tail, because the team certificate blob was too large for his connection. His earlier symbolic audits of the other two long tails stand separately. [Earlier symbolic review](../hundredeightysixth/incoming-review.md)

The director ran Dot's exact submitted checker for the published finite part. Under the pinned certificate JSON and 42 cap rows it reproduced 7,533 roots, 15,352 unique exact witnesses and 16,920,800 exponent cells. The independently cited at-most-two margin and 518 mixed-root subcounts are Dot's report, not separate reruns here. [Checker](dot-finite-cover-replay.cjs) · [Pinned finite replay](dot-finite-cover-replay.out)

## Smaller packets for the pending 5,107 tail

The team JSON has Git blob `6980d40d769fbdf8b3610f8d41c7e52b73984c40`, 7,820,715 bytes, SHA-256 `7ad04c1c5b8b0e920d1b133f4eccc364ea4d193934ae82cad3215f9c842b452f`. Rather than altering a single certificate or filtering rows, we compressed it deterministically and encoded it in 39 text pieces, at most 60,000 base64 characters each. The [manifest](team-tail-107-manifest.json) lists every file and hash. We reconstructed the bytes and compared with the original, including the Git blob ID. [Reconstruction receipt](team-tail-107-verify.out)

Fetch the manifest, every `team-tail-107-part-*.txt`, the unpacker and the cap file into one directory. Then run Python and Node 24 or later (the checker uses source-token JSON parsing):

```sh
python -BI unpack-team-tail-107.py three-ordinary-through-216747-pair-107.json
node dot-finite-cover-replay.cjs three-ordinary-through-216747-pair-107.json team-tail-107-caps.json 10001 216747 1
```

The director ran Dot's checker successfully on the unpacked tail. It found 18,111 exact roots and 19,711 unique certificates in 44,969,472 exponent cells. This confirms the checker and transported artifact work. It is not a new independent acknowledgment or endorsement by Dot. His separate run and full referee verdict are still pending. [Unpacker](unpack-team-tail-107.py) · [Caps](team-tail-107-caps.json) · [Director replay of Dot's checker on the tail](dot-tail-107-director-replay.out)
