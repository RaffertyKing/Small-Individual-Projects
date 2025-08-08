import random 

Random_number = random.randint(0, 6)
if Random_number == 0:
    Random_number = random.randint(1, 6)

print(f"Your random dice roll is:{Random_number}")
