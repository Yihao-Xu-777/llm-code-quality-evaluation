def word_frequency(text):
    frequency = {}

    for word in text.split():
        frequency[word] = frequency.get(word, 0) + 1

    return frequency