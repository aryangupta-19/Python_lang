# list 
marks = [23, 34, 21, 22, 26]

print( marks, "Type of marks: ", type(marks))
print("Length of marks: ", len(marks))

#indexes 
print("Value at idx 0: ", marks[0])
print("Value at last idx: ", marks[-1])
print("Value at 2nd last idx: ", marks[-2])
print("Value at 3 idx: ", marks[2])

#slicing 
print("Slicing from idx 2 to 4 ", marks[2:4]) #st idx is included ending is not included 4
print("Slicing from idx 3rd last  to last ", marks[-3:-1])

for score in marks:
    print("Mrks gained : ", score)

# LISTS IN PYTHON ARE MUTABLE -> we can add delete update
marks.append(24) # adds value at last index
print("Appended marks list: ", marks)
marks.insert(2, 19)
print("Insert 21 at 2nd index", marks)

# Check presence 
print("Check 23 is present in marks or not: " ,23 in marks)

#empty the list 
marks.clear()
print("Print list elements: ", marks)

print("length of marks list: ", len(marks))