w=input("enter a word")
# if word==word[::-1]:
#     print("palindrome")
# else:
#     print("not a palindrome")    

rev=""
for ch in w:
    rev=ch+rev
if(w==rev):
    print("palindrome")
else:
    print("not a palindrome")          
