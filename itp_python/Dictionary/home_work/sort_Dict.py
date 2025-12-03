# Sort a Dictionary by Keys or Values
data = {'b': 3, 'a': 1, 'c': 2}
print(dict(sorted(data.items())))            # Sort by keys
print(dict(sorted(data.items(), key=lambda x: x[1])))  # Sort by values
