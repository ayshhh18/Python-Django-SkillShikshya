def power(base, exp=2):
    return base**exp

print(power(3))
print(power(2,10))


def add(item, box=[]):
    box.append(item)
    return box

print(add(1))
print(add(2))

def adds(items, boxs=None):
    if boxs is None:
        boxs = []
    boxs.append(items)
    return boxs

print(adds(1))
print(adds(2))