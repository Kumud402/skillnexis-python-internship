#Word Counter from Text File
file=open("ass2.txt","r")
r=file.read()
file.close()
words = r.split()
lines = r.splitlines()

print("Number of words:", len(words))
print("Number of lines:", len(lines))
print("Number of characters:", len(r))
