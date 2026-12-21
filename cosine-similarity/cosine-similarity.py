import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    result=0
    for i in range(0,len(x),1):
        result=result+(x[i]*y[i])
    return result

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    res1=dot_product(a,b);
    res2=math.sqrt(dot_product(a,a))
    res3= math.sqrt(dot_product(b,b))
    if not(res2) or not(res1):
        return 0
    else:
        return (res1)/(res2*res3)
    # Write code here
    pass