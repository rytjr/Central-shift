arr = [25, 10, 5, 1]

for i in range(int(input())):
    money = int(input())
    for i in arr:
        print(money // i, end=" ")
        money = money % i
    print()
    
