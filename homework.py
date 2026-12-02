
eligible_count = 0

while True:
    name = input("Enter voter's name: ")

    if name.lower() == "exit":
        break

    age = int(input("Enter voter's age: "))

    #pvc = input("Does the voter have a PVC? (yes/no): ").lower()

    if age >= 18 and pvc == "yes":
        print(name, "is eligible to vote.")
        eligible_count += 1
    else:
        print(name, "is not eligible to vote.")

print("System Shutting Down")
print("Total eligible voters:", eligible_count)


