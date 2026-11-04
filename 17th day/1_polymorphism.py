# class Dog:
#     def speak(self):
#         return "Woof"

# class Cat:
#     def speak(self):
#         return "Meow"

# class Cow:
#     def speak(self):
#         return "Moo"

# for animal in (Dog(), Cat(), Cow()):
#     print(animal.speak())

class Hen:
    def move(self):
        return "Hen is moving"

class Duck:
    def move(self):
        return "Duck is swimming"

class Pigeon:
    def move(self):
        return "Pigeon is flying"

for bird in(Hen(), Duck(), Pigeon()):
    print(bird.move())