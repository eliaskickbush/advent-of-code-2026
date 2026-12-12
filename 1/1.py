from collections import defaultdict
with open("input") as f:
    count = defaultdict(int)
    for line in f:
        count[int(line)] += 1
    most_frequent = sorted(count.items(), key=lambda x: x[1], reverse=True)
    print(most_frequent[0][0] * most_frequent[1][0] * most_frequent[2][0] )
    print(most_frequent[-1][0] * most_frequent[-2][0] * most_frequent[-3][0])
