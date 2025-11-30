import numpy 

arr = numpy.array([1,2,3,4,5])
print(arr)

#NumPy is used to work with array.The array object in Numpy is called ndArray.
#used np instead of numpy

import numpy as np

arr = np.array([1,2,3,4,5])
print(arr)
print(type(arr))

#To create an ndarray, we can pass a list, tuple or any array-like object into the array() method,
#and it will be converted into an ndarray:

#Using tuple to create a ndArray

arr2 = np.array((1,2,3,4,5))
print(arr2)