# default value on mutable datatypes

def add_item(item, cart = []):
    cart.append(item)
    return cart

print(add_item('apple'))
print(add_item('banana'))

def add_items(items, carts = None):
    if carts is None:
        carts = []
    carts.append(items)
    return carts

print(add_items('apple'))
print(add_items('banana'))