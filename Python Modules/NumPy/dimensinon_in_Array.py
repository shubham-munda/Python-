import numpy as np

arr = np.array((19))
arr2 = np.array([1,2,3])
arr3 = np.array([[1,2,3],[4,5,6]])
arr4 = np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])

print(arr.ndim)
print(arr2.ndim)
print(arr3.ndim)
print(arr4.ndim)
#NumPy Arrays provides the ndim attribute that returns an integer that tells us 
# how many dimensions the array have.

#Numpy only takes one argument

arr5 = np.array([1,2],ndmin=5)

print(arr5)
print('number of dimension : ', arr5.ndim)