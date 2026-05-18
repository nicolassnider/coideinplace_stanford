"""
Assignment
Parenthood is an exciting time with lots happening! One of the most memorable things as a 
parent when you have a baby is hearing them speak their first word. However, it can also be 
interesting to see what words your baby learns and say the most as they grow!

To explore our interest in a baby's vocabulary, write a program that loops over a list of 
words made by a baby, counts the appearance of each word, and then makes a histogram from 
counts. For the histogram formatting, have the words appear vertically and the bars appear 
horizontally. For the bars, represent each appearance of a word with a singular 'x'. See 
below for an example. We've already loaded the list of words from a file for you in the starter 
code. Check it out if you'd like. :)

Histograms can be thought of as a chart that looks like a bunch of connected bars. 
Each bar represents different groups or ranges of numbers. The height of each bar shows how many 
things (like data points or occurrences) fall into that group. In this case, each bar will belong 
to a word the baby said and how tall the bar is depends on how many times the baby said that 
specific word.

When you're done, your output should look similar to this:

mama    : xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
dada    : xxxxxxxxxxxxxxxxxxxxxxxxxx
baba    : xxxxxxxxxxxxxxx
bye-bye : xxxxxxxxxxxxxxxxxxxx
hi      : xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
no      : xxxxxxxxxxxxxxx
juice   : xxxxxxxxxx
please  : xxxxxxx
apple   : xxxxx

In the above example, the word "mama" would have been said 30 times, "dada" would 
have been said 26 times, and so on.
"""

def main():
    words = load_words_from_file("words.txt")
    unique_words = []
    for word in words:
        if word not in unique_words:
            unique_words.append(word)

    for word in unique_words:
        count = count_word(words, word)
        print_histogram_bar(word, count) 


def count_word(words, target_word):
    count = 0
    for word in words:
        if word == target_word:
            count += 1
    return count

def print_histogram_bar(word, count):
    """
    Prints one bar in the histogram.
    
    Uses formatted strings to do so. The 
        {word : <8}
    adds white space after a string to make
    the string take up 8 total characters of space.
    This makes all of our words on the left of the 
    histogram line up nicely. On the other end,
        {'x' * count}
    takes the 'x' string and duplicates it by 'count'
    number of times. So 'x' * 5 would be 'xxxxx'.
    
    Calling print_histogram_bar("mom", 7) would print:
        mom     : xxxxxxx
    """

    print(f"{word : <8}: {'x' * count}")

def load_words_from_file(filepath):
    """
    Loads words from a file into a list and returns it.
    We assume the file to have one word per line.
    Returns a list of strings. You should not modify this
    function.
    """
    words = []
    with open(filepath, 'r') as file_reader:
        for line in file_reader.readlines():
            cleaned_line = line.strip()
            if cleaned_line != '':
                words.append(cleaned_line)
    
    return words