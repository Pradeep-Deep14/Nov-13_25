def my_args(a,b=9,*args,**kwargs):
    print(a,b,args,kwargs)

my_args(1,2,3,4,5,x=6,y=7)

# Output: 1 2 (3, 4, 5) {'x': 6, 'y': 7}
# Explanation:
# a is assigned the value 1
# b is assigned the value 2
# *args captures additional positional arguments (3, 4, 5) as a tuple
# **kwargs captures additional keyword arguments {'x': 6, 'y': 7} as a dictionary   
