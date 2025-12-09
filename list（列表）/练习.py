guests = ["leo", "uki", "jo", "joanne"]
print(guests)
guests[0] = "jeff"
print(
    "\nSorry Leo can't come to the party instead "
    + guests[0].title()
    + " will come to the party"
)
for i in guests:
    print("welcome to our party " + i)
guests.insert(0, "paul")
guests.append("luke")
guests.insert(-1, "curry")
print(guests)
for i in guests:
    print(f"\nHere is an invitation to our party {i}!")

print("\nSorry due to limit table we can only offer two seats")

while len(guests) > 2:
    remove_guest = guests.pop()
    print(
        "Sorry for the inconvience "
        + remove_guest.title()
        + " We only have limited seats"
    )

for guest in guests:
    print(f"\nYou are still in the list {guest}.")

del guests[:]
print(guests)
