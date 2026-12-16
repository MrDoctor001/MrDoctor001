class Text:
    def __init__(self, content):
        self.content = content

    def get_words(self):
        words = []
        current = ""
        for ch in self.content:
            if ch.isalpha():
                current = current + ch.lower()
            else:
                if current != "":
                    words.append(current)
                    current = ""
        if current != "":
            words.append(current)
        return words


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


def read_file(name):
    try:
        with open(name, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("File not found.")
        return ""


def read_input_text():
    print("Enter text. Empty line stops input.")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return " ".join(lines)


def show_menu():
    print()
    print("1. Enter text")
    print("2. Load text from file")
    print("3. Word frequencies")
    print("4. Letter frequencies")
    print("5. Palindromes")
    print("6. Longest words")
    print("7. Sort words by frequency")
    print("8. Find a word")
    print("9. Exit")


def ask_choice():
    raw = input("Choice: ")
    try:
        return int(raw)
    except ValueError:
        return 0


def need_text(text):
    if text == "":
        print("First enter or load text.")
        return False
    return True


def show_word_freq(analyzer):
    table = analyzer.make_table()
    if len(table) == 0:
        print("No words found.")
        return
    print("Word frequencies:")
    for row in table:
        print(row[0], "-", row[1])
    info = (len(analyzer.words), len(analyzer.unique_words()))
    print("Total words:", info[0], "Unique words:", info[1])


def show_letter_freq(analyzer):
    counts = analyzer.letter_counts()
    if len(counts) == 0:
        print("No letters found.")
        return
    print("Letter frequencies:")
    for ch in counts:
        print(ch, "-", counts[ch])


def show_palindromes(analyzer):
    found = []
    for word in analyzer.unique_words():
        if len(word) > 1 and is_palindrome(word):
            found.append(word)
    if len(found) == 0:
        print("No palindromes.")
        return
    print("Palindromes:")
    for word in found:
        print(word)


def show_longest(analyzer):
    words = analyzer.words
    if len(words) == 0:
        print("No words found.")
        return
    max_len = 0
    for word in words:
        if len(word) > max_len:
            max_len = len(word)
    seen = set()
    print("Longest words (length", str(max_len) + "):")
    for word in words:
        if len(word) == max_len and word not in seen:
            print(word)
            seen.add(word)


def show_sorted(analyzer):
    table = analyzer.make_table()
    if len(table) == 0:
        print("No words found.")
        return
    table = sort_by_count(table)
    print("Words sorted by frequency:")
    for row in table:
        print(row[0], "-", row[1])
    check = sorted(analyzer.unique_words())
    print("Alphabetical check:", ", ".join(check))


def show_find(analyzer):
    target = input("Word to find: ").strip().lower()
    if target == "":
        print("Empty word.")
        return
    pos = find_word(analyzer.words, target)
    if pos == -1:
        print("Word not found.")
    else:
        print("Found at position", pos + 1)


def main():
    text = ""
    print("Text analyzer")
    while True:
        show_menu()
        choice = ask_choice()
        if choice == 1:
            text = read_input_text()
            print("Text saved. Words:", len(Text(text).get_words()))
        elif choice == 2:
            name = input("File name: ").strip()
            loaded = read_file(name)
            if loaded != "":
                text = loaded
                print("File loaded. Words:", len(Text(text).get_words()))
        elif choice == 3:
            if need_text(text):
                show_word_freq(Analyzer(Text(text).get_words()))
        elif choice == 4:
            if need_text(text):
                show_letter_freq(Analyzer(Text(text).get_words()))
        elif choice == 5:
            if need_text(text):
                show_palindromes(Analyzer(Text(text).get_words()))
        elif choice == 6:
            if need_text(text):
                show_longest(Analyzer(Text(text).get_words()))
        elif choice == 7:
            if need_text(text):
                show_sorted(Analyzer(Text(text).get_words()))
        elif choice == 8:
            if need_text(text):
                show_find(Analyzer(Text(text).get_words()))
        elif choice == 9:
            print("Goodbye.")
            break
        else:
            print("Enter a number from 1 to 9.")


main()
