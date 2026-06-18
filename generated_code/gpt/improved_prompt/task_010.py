def word_frequency(text):
    frequency = {}
    cleaned_text = ""

    for char in text.lower():
        if char.isalnum() or char.isspace():
            cleaned_text += char
        else:
            cleaned_text += " "

    for word in cleaned_text.split():
        frequency[word] = frequency.get(word, 0) + 1

    return frequency