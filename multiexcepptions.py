try:
    n1,n2 = eval(input("Enter two numbers seperated by comma: "))
    result = n1/n2
    print("result is: ",result)
except ZeroDivisionError:
    print("division by zero is error")
except SyntaxError:
    print("comma is missing enter numbers seprated by comma, like: 1,2")
except:
    print("wrong input")
else:
    print("No exception")
finally:
    print("this will exceute no matter what")