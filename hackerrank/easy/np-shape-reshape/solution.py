import numpy as np 
m = input().split()
lis = [int(i) for i in m]
a = np.array(lis).reshape(3,3)
print(a)


