
print("================================")
print("   PALINDROME & WORD COUNTER")
print("================================")

text = input("Enter a word or sentence: ")

# Palindrome Checker
clean_text = text.replace(" ", "").lower()

if clean_text == clean_text[::-1]:
    print("\nIt is a Palindrome!")
else:
    print("\nIt is not a Palindrome!")

# Word Counter
words = text.split()
word_count = len(words)

print("Total words:", word_count)
print("Total characters:", len(text))

