import random

names = ["Iron Man", "Captain America", "Thor", "Hulk", "Hawkeye", "Black Widow"]

random.shuffle(names)

result = ""

for i in range(len(names)):
    if i == len(names) - 1:
        result += f"and {names[i]}."
    elif i == len(names) - 2:
        result += f"{names[i]} "
    else:
        result += f"{names[i]}, "

print(result)