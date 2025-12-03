'''x=5
y=10
temp=x
x=y
y=temp
print( "x:",x)
print("y:",  y)'''



# x=int(input("Enter any number:"))
# y=int(input("Enter any number:"))
# x=x+y
# y=x-y
# print("value of y",y)
# x=x-y
# print("value of x",x)

x=int(input("Enter any number :"))
y=int(input("Enter any number:"))
x,y = y,x
print("value of y",y)
x=x-y
print("value of x",x)



