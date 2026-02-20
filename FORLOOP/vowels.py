# vowels=['p','y','t','h','o','n']
# for vowel in vowels:
#     print(vowel)


# for text in "python":
#     if text=='o':
#         continue
#     print(text)

word=input('enter a word:')
for letter in word:
    if letter in 'a,e,i,o,u':
       continue
    print(letter)
