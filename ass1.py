def word_frequencies(text):
    # Convert text to lowercase and split into words
    words = text.lower().split()
    
    # Create a dictionary to store word counts
    freq = {}
    for word in words:
        # Remove punctuation from each word
        word = ''.join(char for char in word if char.isalnum())
        if word:
            freq[word] = freq.get(word, 0) + 1
    
    return freq

# Example usage
text = "Python is great, and Python is easy to learn. Python is powerful!"
frequencies = word_frequencies(text)

print("Word Frequencies:")
for word, count in frequencies.items():
    print(f"{word}: {count}")