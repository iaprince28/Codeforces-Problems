for i in range(5):
    x = list(map(int, input().split()))

    if 1 in x:
        row = i
        column = x.index(1)

        print(abs(row - 2) + abs(column - 2))