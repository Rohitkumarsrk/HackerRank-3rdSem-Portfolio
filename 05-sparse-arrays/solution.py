def matchingStrings(stringList, queries):
    # Build a frequency hash map in O(N) time for O(1) average query lookups
    freq = {}
    for s in stringList:
        freq[s] = freq.get(s, 0) + 1

    return [freq.get(q, 0) for q in queries]