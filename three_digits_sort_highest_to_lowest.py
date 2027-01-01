n1 = int(input())
n2 = int(input())
n3 = int(input())

max_val = max(n1, n2, n3)
min_val = min(n1, n2, n3)
mid_val = n1 + n2 + n3 - max_val - min_val

print(max_val)
print(mid_val)
print(min_val)