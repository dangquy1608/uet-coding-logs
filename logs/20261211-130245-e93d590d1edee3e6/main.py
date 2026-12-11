a1, b1, c1 = map(int, input().split())
a2, b2 = map(int, input().split())
a3 = int(input())
TB=((a1 + b1 + c1) + (a2 + b2) * 2 + a3 * 3) / 10
print(f"{TB:.1f}")
