# # Range 
# nums = range(5) # 0, 1 , 2 , 3 , 4   0 -> n-1
# print(nums)

# i = 0
# while(i <= 5):
#     # i+= 1
#     print("counter moved", i)
#     i+= 1

# print("Loop end")


i = 0
while(i <= 5):
    # i+= 1
    print(i * "*")      #concatenation i * string means string repeats i times 
    i+= 1

print("Loop end")


nums = range(5)
for i in nums:
    print(i)



# nums = range(7, 1500)   # range(start, stop , step)
# for i in nums:
#     print(i)

print("Even numbers")
for i in range(2, 80, 2):
    if(i == 24):
        continue
    if(i % 4 == 0):
        print(i)

print("Printed even and divisble by 4 skipped 24")

