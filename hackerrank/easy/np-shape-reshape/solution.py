import numpy as np 
m = input().split()
lis = [int(i) for i in m]
a = np.reshape(np.array(lis),(3,3))
print(a)


