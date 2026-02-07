def add (num1,num2):
    return num1+num2

def multi (num1,num2):
    return num1*num2
def subtract (num1,num2):
    return num1-num2
def div (num1,num2):
    return num1/num2

print('calculator example')

fnum = float(input('enter first number : '))
snum = float(input('enter second number : '))

print('result after addition : ',add(fnum,snum))