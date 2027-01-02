#Read a file and count total line
s= open ("sample.txt","r")
#print(s.read())
lines= s.readlines()
s.close()
print("Total lines-",len(lines))
