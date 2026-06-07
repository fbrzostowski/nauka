class animal:
    animals = []
    total_weight = 0
    def __init__(self, weight, age):

        self.weight = weight
        self.age = age
        animal.animals.append(self)
        animal.total_weight += weight
    def eat(self, food):
        print("this animal is eating" + food)
        self.weight += 1
    def bark(self):
        print("this animal is barking")

cat = animal(5, 3)
dog = animal(10, 5)
class Bird(animal):
    def __init__(self, weight, age, wing_span):
        super().__init__(weight, age)
        self.wing_span = wing_span
    def fly(self):
        print("this bird is flying")
class mammal(animal):
    def __init__(self, weight, age, can_swim):
        super().__init__(weight, age)
        self.can_swim = can_swim
    def swim(self):
        if self.can_swim:
            print("this mammal is swimming")
        else:
            print("this mammal cannot swim")
bird1 = Bird(2, 1, 0.5)
print(animal.total_weight)
mammal1 = mammal(15, 7, True)
mammal1.swim()
cat.bark()
mammal1.bark()