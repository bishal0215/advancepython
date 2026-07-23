import numpy as np

a = np.array([5,10,15,20,25,30])
print(a[1:5])
print(a[0])

b = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print(b[1][2])

print(np.sum(b,axis=1))
print(np.sum(b,axis=0))