attendees = ["Alice", "Bob", "Alice", "Ethan",
             "Bob", "Diana", "Ethan", "Frank"
]

attendees = set(attendees)
count_attendees = len(attendees)

alice_going = "Alice is going" if "Alice" in attendees else ""
print(alice_going)

attendees.add("Grace")

attendees.discard("Bob")
attendees.discard("Bob")

print(attendees)
