def count_words(text):
    word_counts = {}
    
    # to split text into list of words
    words = text.lower().split()
    
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
        
    return word_counts

# Example
text = "AI is the future. The future is now."
print(count_words(text))