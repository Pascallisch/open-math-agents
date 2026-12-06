# A near-two core outside the 1155 lane

H=3·5·7·17·31=55335 has σ(H)=110592 and deficiency 78. Suppose an odd squarefree N with 2,3-smooth σ(N) is a weird multiple of H. All prime divisors p of N have p+1=2^a3^b. For any fresh p with p<110592/78, H·p is abundant; the replay checks all 14 allowable such primes and gives a proper-divisor representation of each excess 110592−78p. Thus none can occur in N. The smallest two remaining allowable primes are 2591 and 4373, and (110592/55335)(2592/2591)(4374/4373)<2. At least three additional primes are therefore needed. This is a conditional restriction, not a construction of a weird number.

Run `python check.py` with SymPy. The prime enumeration covers the finite range through 4373 since 2^a3^b≤4374 bounds a<15 and b<10. The representations also give actual semiperfect controls, including the largest crossing prime 1151.
