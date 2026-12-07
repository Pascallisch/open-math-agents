# AE-T3 · Merge and reflect actual paired windows
       
Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T3  
Original assignment card commit: 2c18c675d375d92a4a55ff6c92f91742e8128571  
Activation: bdaadc911f97d2959b843463d650c20bae322fd0

**Attribution and scope.** This combines Nonexistence II's aligned paired rows and complementary residual viewpoint with my preceding exact-gap return, 2f6ff1d. I read both the aligned-pairs and paired-residual notes before deriving the criterion. The new reflection acts on the paired-coefficient coins, not the original total excess. It neither assumes a complete unit row nor claims a progression forced by abundance alone.

## Test

Write N=KT with gcd(K,T)=1; let n divide gcd(K,E), e=E/n. The distinct exterior row weights x,y,h divide T and are greater than one. Put g=gcd(n,x+y), W=(x+y)/g, M=(K/n)g. Each d dividing M gives a physical matched pair of coins (n/g)dx and (n/g)dy, whose combined contribution divided by n is Wd. Let A be an actual set of normalized unit digits, and H an actual set of normalized digits of the h-row (so both have raw divisor witnesses from K). Allow multiple k in H, including zero if permitted. For a chosen integer cutoff U form

    C_k = { (e-hk-j)/W : j in A } intersect {1,...,U},
    C = union over permitted k of C_k.

Any hit in C gives a witness once the paired coefficient is realizable; retain one certificate (k,j) per candidate. More than one extra row is also allowed: replace hk by any actual weighted subtotal from the reserved rows, with one physical witness per subtotal. No simultaneous use of alternative choices is needed. All distinct exterior weights use disjoint divisor sets by coprimality.

Let D list the divisors d of M with d<=U, Q=sum(D), and S be their subset sums. Ignore C above Q; a candidate equal to Q is immediate. Define the *reflected union*

    F = C union {Q-c : c in C}.

Then S meets F if and only if S meets C. Indeed, a hit at a reflected point Q-c supplies c by taking the complement of the same subset of D. The reflected point need not be a physically attainable residual digit. Reflection takes place only within D and never touches the unit or reserved rows. It is valid even if the reflected point exceeds U.

For nonempty D, set G=max_i(d_i−sum of earlier d_j). By the exact-gap lemma S contains both endpoints of [0,Q] and has no consecutive gap over G. Thus **any run of G consecutive integers in F suffices**, even when no single C_k contains two consecutive integers and even when C itself has no run of length G. Complementation retains positivity of the original candidate c.

## Two actual controls

In each control N=45885=3×5×7×19×23 is strictly primitive abundant with E=390. Here n=g=1, x=19, y=23 and W=42. The companion Python script checks each immediate deletion, verifies the coefficient and unit support exactly, and checks literal distinct proper-divisor witnesses.

- K=15 and h=7. The complete positive candidate lists by k are C_1={9}, C_5={8}, C_19={6}, C_23={5}, before cutoff. At U=6 the two positive reserved digits 19 and 23 supply the adjacent pair {5,6}. The eligible coins [1,3,5] have Q=9 and G=2. No individual k gives the requisite run; both unit and matched supports are incomplete. A corresponding certificate is B=6, k=19, j=5.
- K=35 and h=3. At U=9 the candidate set C={5,6,8,9} has longest run two: k=0,6,42,48 respectively give candidates 9,8,6,5. The divisor coins [1,5,7] have Q=13 and G=4. The reflected union F={4,5,6,7,8,9} now contains a length-four block, despite the missing direct coefficient 7. A certificate is B=5, k=48, j=36, with eight physical proper divisors [1,3,15,21,35,95,105,115].

The remaining arithmetic question is whether first-abundance constraints force such a folded block, or a hit outside this sufficient test, for some choice of rows. The prior E>2 control N=442365 still rules out unconditional positive pairing as stated there.

**Signed: Thing 2**
