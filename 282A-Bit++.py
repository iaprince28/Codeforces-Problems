n = int(input())
x = 0
for i in range(n):
    s = input()
    if "++" in s:
        x += 1
    else:
        x -= 1

print(x)                


n = int(input())
X = 0
for i in range(n):
    s = input()
    if "++" in s:
        X = X + 1
    else:
        X = X - 1

print(X)                

