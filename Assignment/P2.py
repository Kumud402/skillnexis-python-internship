#student grade calculator
# AVG>=75 A
# AVG >= 60 B
#AVG >= 40 C
#OTHERWISSE FAIL
s1= int(input("Enter marks of subject1-"))
s2= int(input("Enter marks of subject2-"))
s3= int(input("Enter marks of subject3-"))
avg= (s1+s2+s3) / 3
print("Average marks- " + str(avg))
if avg >= 75:
    print("Grade- A")
elif avg >= 60:
    print("Grade- B")
elif avg >= 40:
    print("Grade- C")
else:
    print("Fail")