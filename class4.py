import numpy as np
arr = np.arange(1,13)

print(arr.reshape(3,4))
print(arr.reshape(2,6))
print(arr.reshape(2,2,3))

marks = np.array([45,78,65,89,90,95,85,75,80])
print(marks[marks>75])
print(marks[marks<50])




