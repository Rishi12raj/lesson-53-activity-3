def largestarrayelement(a):
    length=len(a)
    if length==1:
        return a[0]
    return max(a[0],largestarrayelement(a[1:]))
a=[1,2,3,64,53,764,821,6400]
print("The largest array element is :",largestarrayelement(a)) 