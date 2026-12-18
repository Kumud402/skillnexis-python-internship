n = int(input("Enter number of terms: "))
#fibonacci series always starts from 0 and 1, next no= sum of 2 previous no
a = 0
b = 1
for i in range(n):# n times 4 steps repeat
    print(a, end=" ")
    c = a + b
    a = b
    b = c
print(range(4))