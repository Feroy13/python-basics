city_name1 = input()
city_name2 = input()
city_name3 = input()

city_name1_length = len(city_name1)
city_name2_length = len(city_name2)
city_name3_length = len(city_name3)

longest_city_name = max(city_name1_length, city_name2_length, city_name3_length)
shortest_city_name = min(city_name1_length, city_name2_length, city_name3_length)

if city_name1_length == shortest_city_name:
    print(city_name1)
elif city_name2_length == shortest_city_name:
    print(city_name2)
else:
    print(city_name3)

if city_name1_length == longest_city_name:
    print(city_name1)
elif city_name2_length == longest_city_name:
    print(city_name2)
else:
    print(city_name3)