n = int(input())
first_digit = n // 100
second_digit = n // 10 % 10
third_digit = n % 10

sum1 = first_digit + second_digit + third_digit
max_val = max(first_digit, second_digit, third_digit)
min_val = min(first_digit, second_digit, third_digit)
mid_val = sum1 - max_val - min_val

if max_val - min_val == mid_val:
    print("Число интересное")
else:
    print("Число неинтересное")