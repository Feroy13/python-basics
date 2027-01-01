string1 = input()
string2 = input()
string3 = input()

len1 = len(string1)
len2 = len(string2)
len3 = len(string3)

if (2 * len2 - len3 - len1) * (2 * len3 - len2 - len1) * (2 * len1 - len2 - len3) == 0:
    print("YES")
else:
    print("NO")