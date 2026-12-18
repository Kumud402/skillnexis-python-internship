#count vowels & consonants
vowels = "a","e","i","o","u"
def counter(word):
    v = 0
    c = 0
    for letter in word.lower():
        if letter in vowels:
            v = v + 1
        elif letter.isalpha():
            c = c + 1
    print("Vowels:", v)
    print("Consonants:", c)
counter("Kumud")