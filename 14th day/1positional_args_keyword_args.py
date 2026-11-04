def greet(name, city):
    return f"Hi {name} from {city}"

print(greet('Asha','Pokhara'))
print(greet(city = 'Pokhara', name = 'Asha'))


def area(l, w):
    return l * w

print(area(w=2,l=5))

print(area(2,w=5))
# print(area(l=5, 2)) #positional args cannot appear after keyword args