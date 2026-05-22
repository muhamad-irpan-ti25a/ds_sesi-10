import numpy as np

list_1 =[1,2,3,7]
list_2 =[3,5,6,9]
list_3 =[11,20,100,20]

sample_array = np.array([list_1,list_2,list_3])

print(sample_array)
print(sample_array.shape)
print(sample_array.reshape((4,3)))