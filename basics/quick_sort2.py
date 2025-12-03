def partition(Array,start,end):
    pivot=Array[start]
    low=start+1
    high=end
    while True:
        while low<=high and Array[high]>=pivot:
            high=high-1
        while low<=high and Array[low]<=pivot:
            low=low+1
            
        if low<=high:
            Array[low],Array[high]=Array[high],Array[low]
        else:
            break
    Array[start],Array[high]=Array[high],Array[start]
    return high
def quick_sort(Array,start,end):
    if start>=end:
        return
    p=partition(Array,start,end)
    quick_sort(Array,start,p-1)
    quick_sort(Array,p+1,end)
percentage=[]
size=int(input("\nEnter the number of percentage marks:"))
for i in range(0,size):
    l=int(input())
    percentage.append(l)
    
print("unsorted list")
print(percentage)
    
quick_sort(percentage,0,size-1)
print("sorted Array in ascending order:")
print(percentage)
Top=[]
for i in range(size-5,size):
    l=percentage[i]
    Top.append(l)
print("percentage of Top 5 subject:",Top)



            
            
        
        