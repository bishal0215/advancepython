import numpy as np

""" 
marks = np.array([78, 85, 92, 88, 76, 95, 89, 84, 91, 87])
print(np.mean(marks))  # Calculate and print the mean of the marks
print(np.percentile(marks, 25))  # Calculate and print the 25th percentile of the marks
print(np.percentile(marks, 75))  # Calculate and print the 75th percentile of the marks

#quantile
print(np.quantile(marks,0.25))
#variance 
a = np.array([70,71,69,70,70])
b = np.array([40,55,70,85,100])

print(np.var(a))
print(np.var(b))
print(np.mean(a))
print(np.mean(b))
print(np.mean(a))

 """
hours = np.array([1,2,3,4,5])
marks = np.array([40,50,60,70,80])
marks2 = np.array([90,80,70,60,50])
print(np.corrcoef(hours,marks))
print(np.corrcoef(hours,marks2))

print(np.cov(hours,marks))
print(np.cov(hours,marks2))
