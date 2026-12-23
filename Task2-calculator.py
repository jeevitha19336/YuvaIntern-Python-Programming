num1=float(input("Enter first number:"))
num2=float(input("Enter the second number:"))
operator=input("Enter operator(+,-,*,/):")
if operator == "+":
  result=num1+num2
  print(result)
elif operator == "-":
  result=num1-num2
  print(result)
elif operator == "*":
  result=num1*num2
  print(result)
elif operator == "/":
  if num2!=0:
    result=num1/num2
    print(result)
  else:
    print("Error:Cannot divide by Zero")
else:
  print("Invalid Operator")
