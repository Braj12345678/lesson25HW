from collections import Counter

my_dict = {'apple': 3, 'banana': 2, 'orange': 3, 'grape': 1, 'strawberry': 2}
value_counts = Counter(my_dict.values())

print(value_counts)
