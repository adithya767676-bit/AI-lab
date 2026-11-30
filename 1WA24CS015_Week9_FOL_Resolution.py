
def resolve(c1, c2):
    result = []

    for a in c1:
        for b in c2:
            if a == '~' + b or b == '~' + a:
                new = (c1 | c2) - {a, b}
                if any('~' + x in new for x in new):
                    continue
                result.append(new)

    return result


def resolution(KB):
    clauses = [set(c) for c in KB]

    while True:
        new = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                for r in resolve(clauses[i], clauses[j]):

                    if len(r) == 0:
                        return True

                    if r not in clauses and r not in new:
                        new.append(r)

        if not new:
            return False

        clauses.extend(new)


KB = [
    ['~Food(Peanuts)', 'Likes(John,Peanuts)'],
    ['~Eats(Anil,Peanuts)', 'Killed(Anil)', 'Food(Peanuts)'],
    ['Eats(Anil,Peanuts)'],
    ['Alive(Anil)'],
    ['~Alive(Anil)', '~Killed(Anil)'],
    ['Killed(Anil)', 'Alive(Anil)'],
    ['~Eats(Anil,Peanuts)', 'Eats(Harry,Peanuts)'],
    ['Food(Apple)'],
    ['Food(Vegetables)'],
    ['~Likes(John,Peanuts)']
]

print("FOL Resolution")

if resolution(KB):
    print("Empty clause derived.")
    print("John likes peanuts - PROVED")
else:
    print("No contradiction found.")