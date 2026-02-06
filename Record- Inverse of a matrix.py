#Program to find the inverse of a matrix.
#Developed by: Udhaya dharshini.T
#RegisterNumber:212225230288
import numpy as np
A = np.array([[2, 1, 1],
              [1, 1, 1],
              [1, -1, 2]])
A_inv = np.linalg.inv(A)
print(A_inv)
