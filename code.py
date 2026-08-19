# print("hello:", "Aryan")
# name = 'aryan'
# age = 20
# age1 = 34.5

# print(type(age))
# print(type(name))

# print(type(age1))

# type conversion + casting 
print("Type Conversion" + "Type Casting")

# age1 = 25
# print(type(age1))  
# print("Type Conversion " + "Type Casting")
# age = int(input("Enter your age: "))

# print(type(age))  
# print(age)

# newAge = int(age) + 1   # typecasting -> mannual conversion 
# print(newAge)

print(1 + 0.25) # typeconversion (auto conversion by compiler) -> implicit 
print(1 + int(3.4)) #explicit 

#Stings 
name = "Tony Stark"
print(name.upper())
print(name.lower())

print(name) #upper and lower didn't changed permanently they made new string and printed therefore 
#python strings are immutable 

print(name.find("on"))  #return index of and python follows zero based indexing 
print(name.find("y"))
print(name.find("i")) # -1

print(name.replace("Tony", "Toni"))
print(name)

# check for presence 
print('S' in name)  # returns true or false if exists or not 

# in is a reserved keyword in python as operator 
