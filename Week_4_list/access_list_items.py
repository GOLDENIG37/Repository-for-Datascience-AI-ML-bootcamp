names = ["Mike", "April", "Blessing", "Golden", "Nene", "Sarah", "Chris"]
print(len(names))

print("Return the last item", names[6])
print("Return the 1st item", names[0])
print("Return the 2nd item", names[1])
print("Return the 3rd item", names[2])

#In the case you'ree not sure of how many times in a list, you can retrieve the last time using 
print("Last time using negative index", names[-6])

# Alternatively you can use the example below
print(names[len(names) - 1])