d = {"a": 1, "b": 2}

print(d.get("a"))

print(d.get("z", 0))

print(list(d))

if "a" in d:
    print(True)

print(len(d))

d.pop("b")
print(d)
print(d.pop("a"))
print(d)

print(d["z"])
