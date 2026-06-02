# Function that takes a string and splits it into a list of words
def break_words(sentence):
    """
    This function breaks a sentence into individual words
    using space (" ") as the separator.
    """
    words = sentence.split(" ")  # Split string into list based on spaces
    return words  # Return the list of words


#Input string
sentence = "All good things come to those who wait"

# Print the result of splitting the string
print(break_words(sentence))