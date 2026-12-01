import random

print("random float:", random.random())
print("random integer 1 to 50:", random.randint(1, 50))
print("random range:", random.randrange(10, 100, 5))

courses = ["mca", "mscit", "cyber security"]
print("random choice:", random.choice(courses))
random.shuffle(courses)
print("shuffled list:", courses)
