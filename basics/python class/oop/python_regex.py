# A RegEx, or Regular Expression, is a sequence of characters that forms a 
# search pattern.

# RegEx can be used to check if a string contains the specified search pattern.




# import re
# txt= "The rain in spain"
# x=re.search("^The.*spain$",txt)
# if x:
#     print("YES!we have a match")
# else:
#     print("NO MATCH")
    
    
# import re
# txt= "The rain in spain"
# x=re.findall("ai",txt)
# print(x)

# import re
# txt= "The rain in spain"
# x=re.search("rain",txt)
# print(x)
    
    
# import re
# txt= "The rain in spain"
# x=re.split("\s",txt,1)
# print(x)
    
    
# import re
# txt= "The rain in spain"
# x=re.sub("\s","9",txt)
# print(x)
    
    
# import re
# txt= "The rain in spain"
# x=re.findall("[a-m]",txt)
# print(x)
    
# import re
# txt= "The rain 678 in spain"
# # Find all digit character
# x=re.findall("\d",txt)
# print(x)
    
    
# import re
# txt= "The rain in spain"
# x=re.findall("sp..n",txt)
# print(x)

    
# zero or more occurance     
# import re
# txt= "The rain in spain"
# x=re.findall("spai.*n",txt)
# print(x)
    
       
    
# one or more occurance     
# import re
# txt= "The rain in spain"
# x=re.findall("spai.+n",txt)
# print(x)
    
    
# zero or one occurance     
# import re
# txt= "The rain in spain"
# x=re.findall("spai.?n",txt)
# print(x)

# Exactly the specified number of occurrences
# import re
# txt= "The rain in spain"
# x=re.findall("sp.{2}n",txt)
# print(x)
  
# import re
# txt= "The rain in spain"
# x=re.findall("rain|spain",txt)
# print(x)
# if x:
#     print("at least one match")
# else:
#     print("no match")



import re
txt= "The rain in spain"
x=re.findall("\AThe",txt)
print(x)
if x:
    print(" match")
else:
    print("no match")

       
    
 
    
    
    
    
    
