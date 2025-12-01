d = {"b": 3, "a": 1, "c": 2}

# Use key=lambda item: item[1] to sort by value
sorted_by_value = dict(sorted(d.items(), key=lambda item: item[0]))
print(sorted_by_value)
