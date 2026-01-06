# Q4. Create a Python dictionary of 3 cities and their populations. Save it to "cities.json"
# 1. Then load the JSON and print each city and its population 
# 2. Ask the user for a new city & its population - update this info in the json file.

import json

with open("cities.json", "r") as file:
    data = json.load(file)

print(data)

# Add new city
new_city = input("Add new city: ")
new_population = int(input("Add new population: "))

data[new_city] = new_population   # update existing data

# Save updated data 
with open("cities.json", "w") as file:
    json.dump(data, file, indent=4)

print(data)