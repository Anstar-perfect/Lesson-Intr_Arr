def minElement(a,size):
    temp = a[0]
    for i in range(1,size):
        temp = min(temp,a[i])
    return temp
def maxElement(a,size):
    temp=a[0]
    for i in range (1,size):
        temp = max(temp,a[i])
    return temp

a=[3,12387,27,673634,21360]
size = len(a)
print('Maximum value of the array:',maxElement(a,size))
print('Minimum value of the array:',minElement(a,size))

    