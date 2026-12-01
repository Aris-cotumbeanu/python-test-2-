try:
    a  = 10
    b = 5
    c = a+b
    d = c+b
    e = d * 2
    result = e/d
    result1 = a/b
    result2 = c * a
    result3 = e * 2
    result4 = a + b + c + d + e
    result5 = a/e
    print("Result is:",result)
    print("Result is:",result1)
    print("Result is:",result2)
    print("Result is:",result3)
    print("Result is:",result4)
    print("Result is:",result5)
except ZeroDivisionError:
    print("Division by zero is error!!")
except ValueError:
    print("Please enter a valid number!")
except:
    print("Wrong input")
else:
    print("No exeptions")
finally:
    print("This will execute no matter what")
