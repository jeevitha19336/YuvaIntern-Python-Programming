a=float(input("Enter mark:"))
b=float(input("Enter mark:"))
c=float(input("Enter mark:"))
d=float(input("Enter mark:"))
e=float(input("Enter mark:"))
sum=a+b+c+d+e
percentage=(sum/500)*100
if percentage>=90:
    print("Grade:A")
elif percentage>=80:
    print("Grade:B")
elif percentage>=70:
    print("Grade:C")
elif percentage>=50:
    print("Grade:D")
else:
    print("Fail")
print("Total:",sum)
print("Percentage:",percentage)
