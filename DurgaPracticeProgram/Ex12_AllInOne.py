#Palindrome
name=input("Enter Details")
name.lower()
reverse= name[::-1]
if name == reverse:
    print("Is Palindrome ")
else:
    print("Is Not Palindrome ")
print("===============================")

for i in range(1,5):
    print("Square Of",i,"=",i**2)

print("==================================")