    #sum of item in the list

# list1=[10,20,40,40]

# total=0
# for i in range(0,len(list1)):
#     total+=list1[i]
# print(total)


        #   ḷargest number
# list1=[10,78,40,40]
# print("largest number in the list is:",max(list1))
          
          
        #   smallest number
# list1=[20,23,56,89]
# print("smallest number in the list is:",min(list1))
      
#       #second largest number
      
# list1=[2,4,78,90,56,45,44,6,]
# list1.sort()
# print(list1)
# print("second largest number in the list is:",(list1[-2]))

      #second smallest number
      
# list1=[2,4,78,56,90,45,44,6,]
# list1.sort()
# print(list1)
# print("second smallest number in the list is:",(list1[1]))
         
         #remove dublicate
# list1=[2,4,4,78,2,22,2,90,56,45,44,77,44,6,]
# list1=list(set(list1))
# print("list1 after removing duplicate:",(list1))

       #intercetion of two list

# list1=[2,4,78,2,90,56,]
# list2=[30,34,67,78,2,4]
# list3=[]
# for i in range(0,len(list1)):
#   for j in range(0,len(list2)):
#       if(list1[i]==list2[j]):
#           list3.append(list1[i])
# print("intercetion of lists:",list3)    
         
          # union of list

# list1=[2,4,78,2,90,56,]
# list2=[30,34,67,78,2,4]
# union=list(set((list1+list2)))
# print("union of list:",(union))

         #difference between list
# list1=[2,4,78,2,90,56,]
# list2=[30,34,67,78,2,4]
# list3=[]
# for i in range(0,len(list1)):
#   for j in range(0,len(list2)):
#       if(list1[i]==list2[j]):
#           list3.append(list1[i])
# print("intercetion of lists:",list(set(list3))) 
# union=list(set((list1+list2)))
# print("union of list:",(union))

     #count number of element in list
     
# list1=[20,20,2,3,4,4,4,4]
# count = 0

# count_20 = 0
# count_2=0
# count_3=0
# count_4 = 0

# for i in list1:
#         count +=1                # count = count + 1
        
#         if i ==20:
#                 count_20 +=1
#         elif i==2:
#                 count_2 +=1
#         elif i ==3:
#                 count_3+=1
#         elif i ==4:
#                 count_4 +=1
        

# print("Total count",count)
# print("20 count",count_20)
# print("3 count",count_3)
# print("4 count",count_4)
# print("2 count",count_2)

        

      #remove occurance element
      
# list1=[20,2,3,4,7,4,8,4,5,4]
# n=int(input ("Enter  which remove from list:"))
# for i in list1:
#         if(i==n):
#                 a=list1.remove(i)
# print("list after remove:",list1)
           
        #     reverse list


# list1=[20,45,67,3,4,5]
# for i in range(len(list1)-1,-1,-1):
#         print("list in reverse order",list1[i])




       # Write a Python program to check if a list is palindrome or not.


# list1=[]
# list2=[]
# n=int(input("Enter numbers in list:"))
# ele=0    
# for i in range(0,n):
        
#         ele=int(input())
#         list1.append(ele)
# print(list1)
# for i in range(len(list1)-1,-1,-1):
#         a=list1[i]
#         list2.append(a)
        
        
# print(list2)
# if(list1==list2):
#         print("list is palindrone:")
# else:
#         print("list is not palindrone")          
        
        

      # Write a Python program to sort a list in asending order.

# list1=[5,8,8,9,0,4]
# n=len(list1)
        
# for i in range (0,n):
#         for j in range(n-i-1):
#                 if(list1[j]>list1[j+1]):
#                         list1[j],list1[j+1] = list1[j+1],list1[j]
# print(list1)


#       # Write a Python program to sort a list in decending order.

# list1=[5,8,8,9,0,4]
# n=len(list1)
        
# for i in range (0,n):
#         for j in range(n-i-1):
#                 if(list1[j]<list1[j+1]):
#                         list1[j],list1[j+1] = list1[j+1],list1[j]
# print(list1)


  
      # Write a Python program to shuffle a list .

# list1=[5,8,8,9,0,4]
# n=len(list1)
        
# for i in range (0,n):
#         for j in range(n-i-1):
                
#                  list1[j],list1[j+1] = list1[j+1],list1[j]
# print(list1)


# #     Write a Python program to merge two sorted lists into a single sorted list.
# li1=[2,4,6,82,3,45,67]
# n=len(li1)
# li2=[2,4,6,82,90,90,89]
# n=len(li1)

# for i in range(0,n): 
#         for j in range(n-i-1):
#                 if(li1[j]>li1[j+1]):
#                         li1[j],li1[j+1] = li1[j+1],li1[j]
#                 if((li2[j]>li2[j+1])):       
#                         li2[j],li2[j+1] = li2[j+1],li2[j]
# print(li1)
# print(li2)
# a=list(set(li1+li2))    #list after merged   
# print(a)       

# n1=len(a)
# for i in range(0,n1): 
#         for j in range(n1-i-1):
#                 if(a[j]>a[j+1]):
#                         a[j],a[j+1] = a[j+1],a[j]
# print(a)  #list sorted merged list 

        #      Write a Python program to insert an element into a sorted list in such a way that the list remains sorted.
# li1=[2,4,6,82,3,45,67]
# n=len(li1)
# for i in range(0,n):
#         for j in range(n-i-1):
#                 if(li1[j]>li1[j+1]):
#                         li1[j],li1[j+1] = li1[j+1],li1[j]
# print(li1)                       
# li1.append(78)
# n2=len(li1)
# for i in range(0,n2):
#         for j in range(n2-i-1):
#                 if(li1[j]>li1[j+1]):
#                         li1[j],li1[j+1] = li1[j+1],li1[j]
# print(li1)
     
     
#      Write a Python program to find the nth largest element in a list.
# li1=[2,4,6,82,3,45,67]
# n=len(li1)
# for i in range(0,n):
#         for j in range(n-i-1):
#                 if(li1[j]>li1[j+1]):
#                         li1[j],li1[j+1] = li1[j+1],li1[j]
# print("sorted list:",li1)
# print("nth largest number:",li1[-1])

#      Write a Python program to find the smallest element in a list.
# li1=[2,4,6,82,3,45,67]
# n=len(li1)
# for i in range(0,n):
#         for j in range(n-i-1):
#                 if(li1[j]>li1[j+1]):
#                         li1[j],li1[j+1] = li1[j+1],li1[j]
# print("sorted list:",li1)
# print("nth largest number:",li1[0])

#        Write a Python program to find the difference between two consecutive elements in a list.

# li1=[2,4,6,82,3,45,67]
# n=len(li1)
# for i in range (0,n):
#         a=li1[i]-li1[i+1]
#         print("difference between two consecutive number:",a)



# Write a Python program to find the mode of a list..

# list1=[20,20,20,20,2,2,2,2,2,2,3,4,4,4,4]


# count_20 = 0
# count_2=0
# count_3=0
# count_4 = 0
# mode=count_20
# for i in list1:
        
#         if i ==20:
#                 count_20 +=1
#         elif i==2:
#                 count_2 +=1
#         elif i ==3:
#                 count_3+=1
#         elif i ==4:
#                 count_4 +=1
        
# if(count_3>count_20 or count_4>count_3 or count_2>count_4):
#         mode=count_3
#         if(count_4>count_3):
#                 mode=count_4
#         if(count_2>count_4):
#                 mode=count_2
# print("mode of list:",mode)

# print("20 count:",count_20)
# print("3 count:",count_3)
# print("4 count:",count_4)
# print("2 count:",count_2)


        #    Write a Python program to find the median of a list.

# li=[3,4,56,78,4,3,4,56,4,4]
# n=len(li)

# for i in range(n):
#         for j in range(n-i-1):
#                 if li[j]>li[j+1]:
#                         li[j],li[j+1] = li[j+1],li[j]
# m=n//2

# print("median of list index:",m)
# print("sorted list is:",li)
        
        #  Write a Python program to find the mean of a list.
        
# li=[3,4,56,78,4,3,4,56,4,4]
# n=len(li)
# total=0
# for i in range(n):
#         total+=li[i]
# a=total/n
# print("mean of list:",a)



#       Write a Python program to find the standard deviation of a list.











# p = [2,3,4,5,6,3,5,43,90]
# a=list(set(p))

# a.sort()
# print(a)
        #    ***index osf string****
# a = "puja wavhal "
# c=a.find('puja')
# print(c)

#******splliting a string******

# p="puja wavhal"
# a=p.split(',')
# print(a)

# ***tuple***

a =(2.3,5,6,7,"puja")
print(a[-1])