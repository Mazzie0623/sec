old = "beep beep i'm in a jeep"
new = list(old)
for i in range(len(new)):
    if new[i] == "e":
        new[i] = "a"
    print(new[i])
