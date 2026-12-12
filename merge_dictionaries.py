dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}


def merge():
    merged = {**dict1, **dict2}
    return merged


print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged Dictionary:", merge())
