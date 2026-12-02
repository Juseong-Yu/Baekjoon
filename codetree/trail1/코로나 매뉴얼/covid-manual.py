count = 0
for i in range(3):
    symptom, temperature = input().split()
    if symptom == "Y" and int(temperature) >= 37:
        count += 1

if count >= 2:
    print("E")
else:
    print("N")