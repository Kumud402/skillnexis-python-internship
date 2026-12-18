#even /odd/prime no check
# no % 2==0 even
# no % 2 !=0 odd
# prime no- divisible by itself only and 1, 2 divisors

no= int(input("Enter any number-"))
#even no
if no % 2 == 0:
    print("It is an even number")
#odd no
else:
    print("It is an odd number")
#prime no
counter=0
for i in range (1, no+1):
    if no % i == 0:
        counter=counter+1
if counter ==2:
    print("It is prime number")
else:
    print("It is not prime number")
