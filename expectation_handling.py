try:
    num=int(input("Enter the nummber : "))
    result=10/num
    print(result)
    
except ZeroDivisionError:
    print("0 can't divide ")
    
except ValueError:
    print("Enter the value again ")
    
finally :
    print("finished")
