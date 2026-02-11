people = {
    "Anna": "0-10",
    "Mark": "10-18",
    "Katia": "18-30",
    "Cars": "30-45",
    "Tom": "45-60",
    "Sofiia": "60-80",
    "Max": ">80"
}

name = input("Enter the name of the person whose age group you want to know: ")

try:
    print(name, "belongs to the age group:", people[name])
except KeyError:
    print("There is no such name in the list")
