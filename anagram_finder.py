""" 
This python script will find one worded anagrams from a word text file.
It compares the letters and prints out only the words that match the letters.

Works only in english language
"""

given_word = input("Insert a word: ").lower()

letters = sorted(list(given_word))

file = open("words.txt")

anagrams = []

lines = file.readlines()
for line in lines:
    list_of_chars = sorted(list(line.strip().lower()))
    if(list_of_chars == letters and "".join(list_of_chars).strip() != given_word):
        anagrams.append(line.strip())

file.close()

if anagrams:
    for anagram in anagrams:
        print(anagram)
else:
    print("Sensible anagrams not found")