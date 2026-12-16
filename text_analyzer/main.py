from text_file import TextFile
from analyzer import Analyzer


def show_menu():
    print("\nText analyzer")
    print("1. Load file  2. Enter text  3. Word frequencies")
    print("4. Letter frequencies  5. Palindromes  6. Longest words")
    print("7. Sort by frequency  8. Search word  9. Save results  0. Exit")


def need_text(analyzer):
    if analyzer is None:
        print("Load text first")
        return False
    if len(analyzer.words) == 0:
        print("No words in the text")
        return False
    return True


def main():
    analyzer = None
    file = TextFile("")
    while True:
        show_menu()
        choice = input("Choice: ").strip()
        if choice == "1":
            path = input("File name: ").strip()
            if path == "":
                print("File name is empty")
            else:
                file = TextFile(path)
                if file.load():
                    analyzer = Analyzer(file.text)
                    analyzer.prepare()
                    print("Text loaded")
        elif choice == "2":
            text = input("Text: ")
            if text.strip() == "":
                print("Text is empty")
            else:
                analyzer = Analyzer(text)
                analyzer.prepare()
                print("Text loaded")
        elif choice == "3" and need_text(analyzer):
            analyzer.show_freq(analyzer.word_count, "Word frequencies:")
        elif choice == "4" and need_text(analyzer):
            analyzer.show_freq(analyzer.letter_count, "Letter frequencies:")
        elif choice == "5" and need_text(analyzer):
            analyzer.show_palindromes()
        elif choice == "6" and need_text(analyzer):
            analyzer.show_longest()
        elif choice == "7" and need_text(analyzer):
            analyzer.show_sorted()
        elif choice == "8" and need_text(analyzer):
            word = input("Word: ").strip()
            if word == "":
                print("Word is empty")
            else:
                analyzer.search_word(word)
        elif choice == "9" and need_text(analyzer):
            path = input("Save file name: ").strip()
            if path == "":
                print("File name is empty")
            elif file.save(path, analyzer.result_lines()):
                print("Saved")
        elif choice == "0":
            print("Bye")
            break
        elif choice not in ["3", "4", "5", "6", "7", "8", "9"]:
            print("Wrong choice")


main()
