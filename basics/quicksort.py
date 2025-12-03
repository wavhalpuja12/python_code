
def partition(array, start, end):
    pivot=array[start]
    low=start+1
    high=end

    while True:

        while low<= high and array[high] >= pivot:
            high=high-1

        while low<= high and array[low] <= pivot:
            low=low+1

        if low<=high:
            array[low], array[high] = array[high], array[low]
        else:
            break

    array[start],array[high]=array[high], array[start]
    return high


def quick_sort(array, start, end):
    if start>=end:
        return
    
    p=partition(array, start, end)

    quick_sort(array, start, p-1)
    quick_sort(array, p+1, end)

percentage=[]
size=int(input("Enter the number of percentage marks: "))
for i in range(0,size):
    l=int(input())
    
    percentage.append(l)

print("Unsorted array")
print(percentage)

quick_sort(percentage, 0, size-1)

print("Sorted array in Ascending Order: ")
print(percentage)

top=[]
for i in range(size-5, size):
    l=percentage[i]
    top.append(l)

print("Percentage of top 5 subject", top)







 
