# Cyclic-gap seed: independent audit and explicit odd control

The proposed three-row criterion is valid. Normalize the proper-divisor center of H to g+[0,B], and let coprime-to-H distinct row multipliers be 1,u,v with u<v. Let 0≤k≤B and assume the maximum cyclic gap among the distinct residues 0,v,…,kv modulo u is at most B+1. For each a∈[0,B−k], put

    Iₐ=[v(a+k), va+uB+B].

For G∈Iₐ, every y∈[a,a+k] satisfies 0≤G−vy≤uB+B. If B<u, the cyclic-gap hypothesis ensures that some y has remainder z=(G−vy) mod u in [0,B]. Then x=(G−vy−z)/u lies in [0,B], since G−vy≤uB+B<u(B+1). If B≥u, the intervals u[0,B]+[0,B] cover all of [0,uB+B] directly; no cyclic-gap assumption is needed. Thus every G in Iₐ is a three-row sum. A cyclic gap of exactly B+1 is allowed: the greatest integer distance to the preceding residue is B.

Each Iₐ has integer length uB+B−vk+1. If this is at least v, consecutive Iₐ meet or are adjacent, yielding precisely

    [vk, (u+v+1)B−vk].

The statement covers k=0 and k=B, including a single shift interval. Translate by (1+u+v)g and by any explicitly represented F disjoint from all three row coin sets. This is a sufficient target window, not a claim that every possible first-abundance excess lies in one.

## Optional multirow extension

For additional multipliers w₁,…,w_t and 0≤k_i≤B, set L=Σw_i k_i. If the residues Σw_i[0,k_i] modulo u have maximum cyclic gap at most B+1, then for each vector 0≤a_i≤B−k_i the sums z+ux+Σw_i y_i cover

    [Σw_i a_i+L, Σw_i a_i+uB+B].

The proof is identical: write y_i=a_i+t_i and choose the residue of Σw_i t_i. Starting with [L,uB+B], append each shift set w_i[0,B−k_i] in an order for which w_i is at most the current interval length whenever B−k_i>0. The translates then meet or are adjacent and the interval grows by w_i(B−k_i). The final interval is

    [L, (1+u+Σw_i)B−L].

Every selected multiplier must index a distinct row coprime to H, and any auxiliary F must use disjoint proper divisors. This ordering condition is sufficient; its failure does not refute an overlap.

## Verified odd first-abundance control

The director's example satisfies all conditions:

    N=13626795=105·13·67·149,   E=164010,
    H=105,  g=18,  B=51,  u=67,  v=149,  k=1,
    F=15·67·149=149745.

The proper-divisor sums of H contain [18,69]. The residues {0,149} modulo 67 are {0,15}, with cyclic gaps 15 and 52=B+1. Also u=67>52 and v−u=82>52, and the shifted windows join since 67·51+51−149+1=3320≥149. The normalized target is

    E−F−18(1+u+v)=10359,

inside [149,10918]. Explicitly,

    164010=149745+67·59+149·69+31,
    59=1+3+5+15+35,
    69=1+5+7+21+35,
    31=1+3+5+7+15.

The F coin is in the 67·149 row, disjoint from rows 1,67,149. The six prime factors are 3,5,7,13,67,149. Their prime-direction deficiencies are 2230130, 881118, 466170, 138030, 3570, 126, respectively, so N is strictly primitive abundant. No pair of proper divisors sums to E. For p=149, an explicit overlap is t=15·67+69=1074, with E−149t=3984=67·59+31 and floor(E/149)=1100.

Run `python3 first-abundance/cyclic-gap-control.py` for exact verification, including the center, cyclic gaps, proper-divisor pair check and prime-direction deficiencies.

The audit also found an F=0 control N=108465176643285=1155·439·3221·66413, E=807510, H=1155, g=3, B=1143, u=3221, v=66413, k=4. Its normalized target is 598605, inside [265652,79327153]; the five residues have maximum cyclic gap 765≤1144. Both u>1144 and v−u>1144. Its normalized coefficients (x,y,z)=(165,1,727) give E=3221·168+66413·4+730. All prime-direction deficiencies were independently checked positive. This second example is not needed for the proof.
