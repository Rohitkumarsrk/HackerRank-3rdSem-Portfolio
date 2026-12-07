def dynamicArray(n, queries):
    # Initialize n empty dynamic sequences and lastAnswer
    arr = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for q_type, x, y in queries:
        idx = (x ^ last_answer) % n
        if q_type == 1:
            arr[idx].append(y)
        elif q_type == 2:
            last_answer = arr[idx][y % len(arr[idx])]
            answers.append(last_answer)

    return answers