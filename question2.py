data = []

print("Enter name,age,height (press blank line to stop):")
while True:
    line = input()
    if not line:
        break
    data.append(tuple(line.split(",")))

# Sorting: name > age > height
data.sort(key=lambda x: (x[0], int(x[1]), int(x[2])))

print(data)
