#temperature converter
#1. we can define both function c and f
#2. we can ask user which on u want to choose
#3. if statement
def fahrenheit(c):
    f= c * 9/5 + 32
    return f
def celsius(f):
    c= (f - 32) * 5/9
    return c

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius \n")
choice = input("Enter your choice:")

if choice == "1":
    temp= float(input("Enter temperature in Celsius: "))
    print("Celsius to Fahrenheit - ",round(fahrenheit(temp),2))
    #print(round(fahrenheit(temp),2))
else:
    temp= float(input("Enter temperature in Fahrenheit: "))
    print("Fahrenheit to Celsius - ",round(celsius(temp),2))
    #print(round(celsius(temp),2))
