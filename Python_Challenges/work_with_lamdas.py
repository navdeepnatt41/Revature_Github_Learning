students: list[tuple[str, int]] = [
        ('alice', 34),
        ('bob', 22),
        ('diana', 19)
]
students.sort(key=lambda x: x[1], reverse=True)
print(students)

elements = []
while True:
    elements.append(input("Add an element"))
    print(elements)
