def compareTriplets(a, b):
    # Compare fixed-size (3-element) rating triplets element-wise
    alice_score = 0
    bob_score = 0

    for i in range(3):
        if a[i] > b[i]:
            alice_score += 1
        elif a[i] < b[i]:
            bob_score += 1

    return [alice_score, bob_score]