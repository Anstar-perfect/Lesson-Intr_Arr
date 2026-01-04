def array_mean(arr,arr_size):
    sum=0
    for i in range(0,arr_size):
        sum+=arr[i]
    return float(sum/arr_size)

def array_median(arr,arr_size):
    sorted(arr)

    if arr_size%2 !=0 :
        return float(arr[int(arr_size/2)])
    return float((arr[int((arr_size-1)/2)]+arr[int(arr_size/2)])/2.0) 
   

arr=[1,3,5,2,2,6,90,912]
arr_size = len(arr)
print('Mean =',array_mean(arr,arr_size))
print('Median =',array_median(arr,arr_size)) 
  
