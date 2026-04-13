import numpy as np

data_type = [('name','S15'),('class',int),('height',float)]
sd = [('Ansh',8,69.9),('Jay',8,63.9),('Hardey',5,62.19)]

students = np.array(sd, dtype = data_type)

print = ("Original array :- ")
print(students)
print("Sort by height :- ")
print(np.sort(students, order='height'))