#dictionary program to count word frequency
phrase="My name is Jim and my favorite color is blue "
words=phrase.lower().split()

c={}
for word in words:
    if word in c:
        c[word]+=1
    else:
        c[word]=1
print(c)
