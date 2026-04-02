from itertools import product

states = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

colors = ['Red', 'Green', 'Blue']

def is_valid(assignment):
    for state in assignment:
        for neighbor in neighbors[state]:
            if neighbor in assignment and assignment[state] == assignment[neighbor]:
                return False
    return True

def solve():
    for values in product(colors, repeat=len(states)):
        assignment = dict(zip(states, values))
        if is_valid(assignment):
            return assignment

solution = solve()

print("Australia Map Coloring Solution:")
for k, v in solution.items():
    print(k, "->", v)