# list to store names
names = []

while True:
    name = input("Enter a name (or press Enter to finish): ")
    if not name:  # stop on empty string
        break
    if name in names:
        print("Existing name")
    else:
        print("New name")
        names.append(name)

# print all names in order
print("\nAll names entered:")
for name in names:
    print(name)
