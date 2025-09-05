# Word Frequency Counter

def word_frequency(text):
    
    words = text.lower().split()
    
    # Remove punctuation
    words = [word.strip(".,!?;:()[]{}\"'") for word in words]
    
    freq = {}
    for word in words:
        if word:
            freq[word] = freq.get(word, 0) + 1
    
    return freq

if __name__ == "__main__":
    text = input("Enter some text:\n")
    frequencies = word_frequency(text)
    
    print("\nWord Frequencies:")
    for word, count in frequencies.items():
        print(f"{word}: {count}")
