# Create an empty list
my_list = []

#Append items to list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Insert value at specific index
my_list.insert(1, 15)

# Extend list with another list
my_list.extend([50, 60, 70])

#Remove last item
my_list.pop()
print(my_list)

# Sort in ascending order
my_list.sort()
print(my_list)

# Find and print index of 30
print(my_list.index(30))