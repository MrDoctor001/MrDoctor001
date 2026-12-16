from analysis import find_palindromes, find_longest, sort_by_count, make_pairs


class Analyzer:
    def __init__(self, text):
        self.text = text
        self.words = []
        self.word_count = {}
        self.letter_count = {}
        self.table = []

    def prepare(self):
        self.table = []
        self.words = []
        for row in self.text.split("\n"):
            self.table.append(split_words(row))
        for row in self.table:
            for word in row:
                self.words.append(word)
        self.word_count = count_items(self.words)
        letters = []
        for ch in self.text.lower():
            if ch.isalpha():
                letters.append(ch)
        self.letter_count = count_items(letters)

    def show_freq(self, freq, title):
        print(title)
        for word in freq:
            print(word, "-", freq[word])

    def show_palindromes(self):
        items = find_palindromes(self.words)
        if len(items) == 0:
            print("No palindromes")
        else:
            print("Palindromes:")
            for word in items:
                print(word)

    def show_longest(self):
        print("Longest words:")
        for word in find_longest(self.words):
            print(word, len(word))

    def show_sorted(self):
        pairs = make_pairs(self.word_count)
        sort_by_count(pairs)
        print("Words by frequency:")
        for pair in pairs:
            print(pair[0], "-", pair[1])

    def search_word(self, word):
        target = clean_word(word)
        pos = find_word(self.words, target)
        if pos == -1:
            print("Word not found")
        else:
            print("Found at position", pos + 1)
            print("Count:", self.word_count[target])

    def result_lines(self):
        lines = ["Words: " + str(len(self.words)), "Frequencies:"]
        pairs = make_pairs(self.word_count)
        sort_by_count(pairs)
        for pair in pairs:
            lines.append(pair[0] + " " + str(pair[1]))
        lines.append("Palindromes:")
        for word in find_palindromes(self.words):
            lines.append(word)
        lines.append("Longest:")
        for word in find_longest(self.words):
            lines.append(word)
        return lines


def clean_word(word):
    result = ""
    for ch in word.lower():
        if ch.isalpha():
            result = result + ch
    return result


def split_words(text):
    words = []
    for part in text.split():
        word = clean_word(part)
        if word != "":
            words.append(word)
    return words


def count_items(items):
    freq = {}
    for item in items:
        if item in freq:
            freq[item] = freq[item] + 1
        else:
            freq[item] = 1
    return freq


def find_word(words, target):
    for i in range(len(words)):
        if words[i] == target:
            return i
    return -1
