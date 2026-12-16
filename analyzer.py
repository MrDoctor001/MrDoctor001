class Analyzer:
    def __init__(self, words):
        self.words = words

    def word_counts(self):
        counts = {}
        for word in self.words:
            if word in counts:
                counts[word] = counts[word] + 1
            else:
                counts[word] = 1
        return counts

    def letter_counts(self):
        counts = {}
        for word in self.words:
            for ch in word:
                if ch in counts:
                    counts[ch] = counts[ch] + 1
                else:
                    counts[ch] = 1
        return counts

    def unique_words(self):
        unique = set()
        for word in self.words:
            unique.add(word)
        return unique

    def make_table(self):
        counts = self.word_counts()
        table = []
        for word in counts:
            table.append([word, counts[word]])
        return table


def is_palindrome(word):
    if len(word) <= 1:
        return True
    if word[0] != word[len(word) - 1]:
        return False
    return is_palindrome(word[1:len(word) - 1])


def find_word(words, target):
    i = 0
    while i < len(words):
        if words[i] == target:
            return i
        i = i + 1
    return -1


def sort_by_count(table):
    n = len(table)
    for i in range(n):
        for j in range(0, n - i - 1):
            if table[j][1] < table[j + 1][1]:
                table[j], table[j + 1] = table[j + 1], table[j]
            elif table[j][1] == table[j + 1][1] and table[j][0] > table[j + 1][0]:
                table[j], table[j + 1] = table[j + 1], table[j]
    return table
