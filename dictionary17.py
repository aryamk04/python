my_dict={'aple':5,'banana':2,'cherry':8}
asc=dict(sorted(my_dict.items()))
print("Ascending order:",asc)
desc=dict(sorted(my_dict.items(),
reverse=True))
print("Descending order:",desc)
