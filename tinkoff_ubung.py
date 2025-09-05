for k in range(int(input())):
    n, bob, alice = map(int, input().split())
    if (alice - bob) % 5 == 0 or abs(alice - bob) == 1:
        print('NO')
    else:
        print('YES')
