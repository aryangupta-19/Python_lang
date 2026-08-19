# set is a unique item's collection 
# set is created using curly braces 

marks = {22, 23, 12, 12, 23, 33}
#it will store 23, 33 only one time therefore len will 4 
print("Check length of marks-set: ", len(marks))

for score in marks: 
    print("score:", score)


# dictionary -> collection of key-value pairs 
#lets store student-marks-subject

marksd = {"Math": 99, "English": 89, "Physics": 100} #keys can't be duplicate but values can be
print("Check type of marksd: ", type(marksd))
marksd["English"] = 44      #used to update and also used to add new element 
print("Print marksd: ", marksd)
print("Marks of Physics: ", marksd["Physics"])

for key in marksd:
    print(key, marksd[key])

#Note -> Mutable datatypes are slow as compared to immutable 
# therefore tuples are fast than lists 
# therefore when we have to use data update data use lists otherwise use tuples 