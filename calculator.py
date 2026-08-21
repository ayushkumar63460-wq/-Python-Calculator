num1 = float(input("Enter your Number:"))
operator = input("Enter opeartor (+,-,*,/):")
num2 = float(input("Enter your Number:"))

if operator == "+":
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")
elif operator == "-":
    result = num1 - num2
    print(f"Result: {num1} + {num2} = {result}")
elif operator == "*":
      result = num1 * num2
      print(f"Result: {num1} x {num2} = {result}")
elif operator == "/":
    if num2 != 0:
       result = num1 / num2
       print(f"Result: {num1} / {num2} = {result}")
    else:
        print("ERROR: ~~Divison with zero is not allowed.")
else:
    print("INVALID Operator! please use (+,-,*,/):")

