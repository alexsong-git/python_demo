d = {'a': 1, 'b': 2}

for k in d.keys():
    print(d[k])

d.keys()
d.values()
d.items()
for k, v in d.items():
    print(k, v)

d.get('a')
d.get('c', -1)

d.setdefault('c', 10)
d.setdefault('c', 100)

d.clear()
