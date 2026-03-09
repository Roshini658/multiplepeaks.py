def find_peaks(arr): #function to find all peak elements
    n=len(arr) #find length of array
    peaks=[] #list to store peak elements
    if n==1: #if only one element
        peaks.append(arr[0]) #that element is peak
        return peaks #return peaks list
    low=0 #starting index
    high=n-1 #last index
    while low<=high: #run loop while search space exists
        mid=(low+high)//2 #find middle index
        if mid==0 and arr[mid]>arr[mid+1]: #check first element
            peaks.append(arr[mid]) #add peak to list
            low=mid+1 #move right
        elif mid==n-1 and arr[mid]>arr[mid-1]: #check last element
            peaks.append(arr[mid]) #add peak to list
            high=mid-1 #move left
        elif mid>0 and mid<n-1 and arr[mid]>arr[mid-1] and arr[mid]>arr[mid+1]: #check middle peak
            peaks.append(arr[mid]) #add peak to list
            low=mid+1 #continue searching right
        elif mid>0 and arr[mid]<arr[mid-1]: #if left neighbour greater
            high=mid-1 #move to left side
        else: #otherwise go right
            low=mid+1 #move to right side
    return peaks #return all peaks

arr=[1,3,2,5,4,7,6] #example array
print(find_peaks(arr)) #print peak elements
