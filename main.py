from text import Text
from analyzer import Analyzer, is_palindrome, find_word, sort_by_count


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

def make_analyzer(text):
    return Analyzer(Text(text).get_words())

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
                show_word_freq(make_analyzer(text))
        elif choice == 4:
            if need_text(text):
                show_letter_freq(make_analyzer(text))
        elif choice == 5:
            if need_text(text):
                show_palindromes(make_analyzer(text))
        elif choice == 6:
            if need_text(text):
                show_longest(make_analyzer(text))
        elif choice == 7:
            if need_text(text):
                show_sorted(make_analyzer(text))
        elif choice == 8:
            if need_text(text):
                show_find(make_analyzer(text))
        elif choice == 9:
            print("Goodbye.")
            break
        else:
            print("Enter a number from 1 to 9.")

main()
