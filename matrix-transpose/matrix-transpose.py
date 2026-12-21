import numpy as np


def swapp(a,b):
    return (b,a);
def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here

    n=len(A)
    m=len(A[0])
    arr = [[0] * n for _ in range(m)]
    for r in range(0,m,1):
        for c in range(0,n,1):
            arr[r][c]=A[c][r]
    return arr
    pass
