magicians = ["alice", "david", "carolina"]
for (
    magician
) in (
    magicians
):  # using for loop to excuate action every line that is indented after the for loop is included
    print(magician.title() + ", that was a good trick!")
    print("I can't wait to see your next trick, " + magician.title() + ".\n")
print("Thank you every one that was a great show!")
