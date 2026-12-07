# C5 equality and Posca's original D0

Independent algebraic review, 2026-12-07; not Dot approval. No C4 replay was run.

Duet progress a6e230931f03 asks about the one-repeat stabilization equality E = B(X−1)−AX = 0. Posca progress 5e24f94bdcdc, three-block class X < Y < s6, defines instead D0 = AXY−B(X−1)(Y−1), and RESULT f3f8f480e3c3 reports OPEN_D0 = 0 for that condition. Those expressions are different. Indeed, with common A,B,X,Y, E=0 implies D0=AX>0. Therefore the original OPEN_D0 count alone is not a count of the C5 equality. P7 RESULT 7bc452f19712 labels E=0 'OPEN_D0 / E0' and reports it occurred zero times, a naming ambiguity requiring care when interpreting the original count.

The C5 equality is nevertheless impossible for every actual E942 node with the stated fresh X: AX=B(X−1) implies X divides B. Here B=105H, X>942 is prime and fresh relative to the prefix H, so X divides neither H nor 105. This argument is independent of the counter and all height bounds. The separate pair determinant D=AXY−B(X−1)(Y−1) and the zero resultant have their own arguments and should not be conflated with the one-repeat E.
