def mod(a,b):
    return a % b
#print(mod(5,2))

def func(x,y):
    if (y==0):
        return x
    else:
        print("else")
        return func(y, mod(x,y))

print(func(775,527))