try:
    num1 =int(input("Enter a number: "))
    num2 =int(input("Enter a number: "))
    result = num1/num2
    print("Result is : ",result)
    print("Result is : ",result1)

except ZeroDivisionError:
    print("division by zero is not allowed")
except ValueError:
    print("please enter a numerical value")
except NameError as ex:
    print("the exception is" ,ex)
except:
    print("some error occurred")
finally:
    print("I will execute no matter what happens")

