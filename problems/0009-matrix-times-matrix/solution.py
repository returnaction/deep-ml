import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    X = np.array(a)
    Y = np.array(b)
    if X.shape[1] != Y.shape[0]:
        return -1
    return (X @ Y).tolist()