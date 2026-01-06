# Loops allow us to repeat code multiple times without the same code written over and over.

# Iterate - to go over again
# Iterable - an interable is something you can iterate over (e.g: List, string)/



print("")
print("")
print("="* 50)
print("Loop through range of numbers")
print("="* 50)
print("")
print("")

found = False

for num in range(1, 1001):
    guess = int(input("Guess the number"))
    if guess == 42:
        print("Correct")
        break
    if not found:
        print("Try again")


