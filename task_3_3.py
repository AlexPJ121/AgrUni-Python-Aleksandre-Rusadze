word = input('write the word you want to check: ')
a='abcdefghijklmnopqrstuvwxyz'
characters=word.lower() #pirveli uppercasedan 'dacva'
letters=[]
for i in characters:
  if i in a:
    letters.append(i)
if letters == letters[::-1]:
  print('is palindrome')
else:
  print('is not palindrome')
