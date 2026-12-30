operater=input("which operater do you want to use today")
def add(num1,num2):
    total=num1+num2
    return total

def subtract(num3,num4):
    total_sub=num3-num4
    return total_sub

def multiply(num5,num6):
    total_multiply=num5*num6
    return total_multiply

def div(num7,num8):
    total_div=num7/num8
    return total_div

if operater=="addition":
  try:
   num1=int(input("enter a number to add"))
   num2=int(input("enter a number to add"))
  except ValueError:
   print("sorry the number that you entered is not a number")
  else:
   result= add(num1,num2)
   print("the result is:",result)

if operater=="subtraction":
 try:
  num3=int(input("enter a number to subtract "))
  num4=int(input("enter a number to subtract by"))
 except ValueError:
   print("sorry the number that you entered is not a number")
 else:
  sub_resut= subtract(num3,num4)
  print("the result is:",sub_resut)

if operater=="multiplication":
 try:
  num5=int(input("enter a number to multiply"))
  num6=int(input("enter a number to multiply"))
 except ValueError:
   print("sorry the number that you entered is not a number")
 else:
  result_m= multiply(num5,num6)
  print("the result is:",result_m)

if operater=="division":
 try:
  num7=int(input("enter a number to divide"))
  num8=int(input("enter a number to divide by"))
 except ValueError:
   print("sorry the number that you entered is not a number")
 except ZeroDivisionError:
  print("sorry you enetred one of the numbers as zero so you cannot divide but the result will be zero")
 else:
  result_div= div(num7,num8)
  print("the result is:",result_div)

print("thank you for using the calculater")


