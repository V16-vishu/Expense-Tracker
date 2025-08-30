def is_palindrome(word):
    # Convert word to lowercase
    word = word.lower()
    
    # Compare string with its reverse
    return word == word[::-1]

# Example usage
word = input("Enter a word: ")

if is_palindrome(word):
    print(f"'{word}' is a palindrome")
else:
    print(f"'{word}' is not a palindrome")