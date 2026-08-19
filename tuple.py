# tuple are immutable
# note lists are created with square brackets but tuples are created with round bracket 
marks = (23, 24, 12, 22, 21, 23, 22, 23)  # more readable 
marks2 = 23, 24, 22, 21, 20
# both marks and marks2 are tuples 
print("Check type of marks2: ", type(marks2))

print("Marks at index 2: ",marks[2])

print("Check how many times 23 exists in tuple: ",marks.count(23))

print("Check first index of 23: ", marks.index(23))

# try update 
# marks[0] = 33    #gives error in tuple 
print(marks[0])


