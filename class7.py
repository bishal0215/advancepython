import numpy as np 
""" number = np.array(10,20,30,40,50,60)
matrix = number.reshape(2,3)
arr = np.arange(1,13) """
""" 
marks = np.array([
    [80,85],
    [90,95]
])

flat=marks.flatten()#copy garchh independent memory hunchh 
print(flat)

flat = marks.ravel() # ravel= view banaunchh share memory
print(flat)

flat=marks.transpose()
print(flat)

flat = marks.resize()
print(flat) """
""" 
#example of sales
sales = np.array([
    [12000,13000,25000,12500],
    [22000,23000,15000,22500],
    [32000,14000,26000,17000]

])
print('monthly sales')
print(sales)

print("\nTotal sales per month")
print(np.sum(sales,axis=1))

print("\nWeekly sales Across all months")
print(np.sum(sales,axis=0)) """

""" arr1 = np.array([10,20,30])
arr2 = np.array([40,50,60])
result = np.concatenate((arr1,arr2))

print(result) """


arr1 = np.array([
    [1,2,3],
    [4,5,6]
])

arr2 = np.array([
    [7,8,9],
    [1,2,3]
])
result = np.concatenate((arr1,arr2),axis=0)
print(result)
result = np.concatenate((arr1,arr2),axis=1)
print(result)