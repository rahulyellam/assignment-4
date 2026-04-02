districts = [
    "Adilabad","Nirmal","Komaram Bheem","Mancherial","Nizamabad","Jagitial",
    "Peddapalli","Karimnagar","Rajanna","Medak","Sangareddy","Siddipet",
    "Warangal Urban","Warangal Rural","Jangaon","Mahabubabad","Bhadradri",
    "Khammam","Nalgonda","Suryapet","Yadadri","Medchal","Hyderabad",
    "Rangareddy","Vikarabad","Mahabubnagar","Narayanpet","Wanaparthy",
    "Nagarkurnool","Jogulamba","Mulugu","Jayashankar","Kamareddy"
]

# Simplified adjacency (example connections)
neighbors = {
    "Hyderabad": ["Medchal", "Rangareddy"],
    "Rangareddy": ["Hyderabad", "Vikarabad", "Mahabubnagar"],
    "Medchal": ["Hyderabad", "Siddipet"],
    "Karimnagar": ["Jagitial", "Peddapalli"],
    "Warangal Urban": ["Warangal Rural", "Jangaon"],
    "Nalgonda": ["Suryapet", "Yadadri"],
    "Khammam": ["Bhadradri"],
}

colors = ['Red', 'Green', 'Blue', 'Yellow']

assignment = {}

def is_valid(district, color):
    for neighbor in neighbors.get(district, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(index):
    if index == len(districts):
        return True

    district = districts[index]

    for color in colors:
        if is_valid(district, color):
            assignment[district] = color
            if backtrack(index + 1):
                return True
            del assignment[district]

    return False

backtrack(0)

print("\nTelangana Map Coloring:")
for k, v in assignment.items():
    print(k, "->", v)