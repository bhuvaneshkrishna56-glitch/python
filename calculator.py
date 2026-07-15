#calculator

a=int(input())
b=int(input())
print("1.addition")     
print("2.subtraction")
print("3.multiplication")
print("4.division")
choice=int(input())     
if choice==1:
    print(a+b)      
elif choice==2:
    print(a-b)  
elif choice==3:
    print(a*b)
elif choice==4:
    print(a/b)
else:
    print("invalid choice")