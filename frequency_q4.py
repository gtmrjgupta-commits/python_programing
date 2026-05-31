text = input("Enter String :")
frequency ={}
for char in text:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char]=1

print("\nCharacter Frequencies : ")

for char,count in frequency.items():
    print(char, ":", count)


# Pet Shop Inventory System

# Empty list to store pets
pets = []

# Taking pet names from the shop owner
while True:
    pet = input("Enter pet name (type 'no pet' to stop): ")

    if pet.lower() == "no pet":
        break

    pets.append(pet)

# Customer searches for a pet
search_pet = input("\nEnter the pet you are looking for: ")

# Checking availability
if search_pet in pets:
    print(search_pet, "is available in the shop.")
else:
    print(search_pet, "is not available in the shop.")
