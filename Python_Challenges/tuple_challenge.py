students = [
        ("Alice", 20, "A"),
        ("Bob", 19, "B"),
        ("Charlie", 21, "A"),
        ("Diana", 20, "C")
]

print([s for s in students if s[2] == "A"])
print([s[0] for s in students])
print([(s[0],s[1],"B") if s[1] == 20 else s for s in students])
