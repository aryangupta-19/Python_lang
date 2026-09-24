import numpy as np

X = np.array([[1000, 2], [1500, 3], [2000, 4], [2500, 4], [3000, 5]], dtype=float)
y = np.array([200, 300, 400, 500, 600], dtype=float)

m = len(y)

w1 = 0
w2 = 0
b = 0

alpha = 0.000001 # Learning rate

iterations = 10000

for i in range(iterations):
    y_pred = b + w1*X[:,0] + w2*X[:,1]
    
    error = y_pred - y
    
    cost = (1/(2 * m))*np.sum(error**2) # square error
    
    dw1 = (1/m) * np.sum(error * X[:,0])
    dw2 = (1/m) * np.sum(error * X[:,1])
    db =  (1 / m) * np.sum(error)
    
    
    w1 = w1 - alpha * dw1
    w2 = w2 - alpha * dw2
    b = b - alpha * db

    if i % 1000 == 0:
            print("Iteration:", i, "Cost:", cost)

    print("\nFinal Parameters:")
    print("w1 =", w1)
    print("w2 =", w2)
    print("b =", b)























   

   
    