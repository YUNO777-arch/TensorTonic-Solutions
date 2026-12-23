from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x.sort();
    dict={}
    maxi=0
    sum=0
    n=len(x)
    val=0
    for item in x:
        dict[item]=dict.get(item,0)+1;
        if dict[item]>maxi:
            maxi=dict[item]
            val=item
        sum= sum+item
    sum=(sum/n);
    med=x[n//2]+x[(n-1)//2]
    med/=2
    return  {"mean": sum, "median": med, "mode":val}
    pass