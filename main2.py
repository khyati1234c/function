def add(num1,num2):
    sum=num1+num2
    return sum
def sub(num1,num2):
    dif=num1-num2
    return dif
def prod(num1,num2):
    p=num1*num2
    return p
def di(num1,num2):
    qu=num1/num2
    return qu
num1=int(input("enter the first number "))
num2=int(input("enter the second number "))
s=add(num1,num2)
print(f"sum of {num1} and {num2} is {s}")

d=sub(num1,num2)
print(f"difference of {num1} and {num2} is {d}")

p=prod(num1,num2)
print(f"product of {num1} and {num2} is {p}")

q=di(num1,num2)
print(f"quotiont of {num1} and {num2} is {q}")
