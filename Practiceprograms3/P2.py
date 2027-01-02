# Write a program to merge two text files.
sample= open("sample.txt","r")
s= sample.read()
sample.close()

sample1= open("sample1.txt","r")
s1= sample1.read()
sample1.close()

merge=open("merge.txt","w")
merge.write(s)
print("\n")
merge.write(s1)
merge.close()

print("Files merged into merged.txt")