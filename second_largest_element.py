def sec_max_element(a,size):
    a.sort()
    return a[size-1]

a = [132,34282187,8374,7374,2493]
size = len(a)
print('The Second Largest Element is:',sec_max_element(a,size))
#####

def print2largest(a,a_size):
    largest=secondLargest=-2187932783832
    for i in range(a_size):
        if a[i]>largest:
            secondLargest=largest
            largest=a[i]
        elif (a[i]>secondLargest and a[i] !=largest):
            secondLargest=a[i]
    print(secondLargest)
a=[1,232,123,2893,133]    
a_size = len(a)
print2largest(a,a_size)       
