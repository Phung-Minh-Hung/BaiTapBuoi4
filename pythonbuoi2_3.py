import string
text = input("nhập văn bản:")
for ch in string.punctuation:
    text = text.replace(ch,"")

text = text.lower()

words = words.split()

word_count = {}

for word in words :
    if word