# Sum function 
def sum(a, b):
    print( a + b )

sum(3,4)
print(sum(2,3))

def calc_gst(price):        # parameters 
    newprice = price + price * 0.18
    return newprice

print(calc_gst(300))   # arguments 

#functions -> Inbuilt functions eg print() is a function len(marks) function max() type() min()

# module functions -> collection of related functions, related classes, related variables 
# eg math
# 
import math
print(dir(math)) # what math includes

from math import sqrt, log2
print(sqrt(81))
print(log2(16)) # tells at what powet 16 comes

import random
print(random.random()) # generate random no. 0 to 1
print(random.randint(1, 8)) # generates values in range 
