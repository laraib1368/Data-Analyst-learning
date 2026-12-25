import numpy as np
a=np.array([20,40,60,70])
print("Sum:",np.sum(a))
print("Min:",np.min(a))
print("Max:",np.max(a))
print("Average:",np.mean(a))
print("Median:",np.median(a))
print("Count:",np.size(a))
print("Product:",np.prod(a))
print("Cumulative sum:",np.cumsum(a))
print("Cumulative Product:",np.cumprod(a))



price=np.array([100,150,199,200,250,130])
quantity=np.array([10,50,30,40,30,10])
print(price,"\n",quantity)
b=np.cumprod([price,quantity],axis=0)
print(np.sum(b[1]))
