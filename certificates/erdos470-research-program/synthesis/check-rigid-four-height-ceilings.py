"""Check base-size comparisons and round the exact height recurrence in hundredths."""
assert 121**100 < 100**100 * 10**15
assert 28**10 < 10**15
assert 9**100 < 10**105
assert 16*1201 < 25*28**2
expected = [[4, 9, 17, 33], [4, 7, 17, 33], [4, 7, 13, 32], [4, 7, 13, 25]]
for position in range(4):
    weights = [160 if i == position else 101 for i in range(4)]
    heights = []
    for i in range(4):
        numerator = 7 + sum(w*a for w, a in zip(weights, heights)) + sum(weights[i:])
        heights.append((numerator - 1)//100)
    assert heights == expected[position]
    print(position + 1, heights)
