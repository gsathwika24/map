l=[5,10,15,20,25,30]
from functools import reduce
k=reduce(lambda x,y:x+y,filter(lambda x:x%5==0,map(lambda x:x**2,l)))
print(k)