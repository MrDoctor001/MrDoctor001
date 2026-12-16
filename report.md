# Text analyzer

Course: Algorithmization and Programming Languages

Team: Мейрамбек, Дияр, Арнур

Group:

## Description

The program reads text from the keyboard or from a file and shows word frequencies, letter frequencies, palindromes, the longest words, words sorted by frequency, and a search for one word.

## Problem

Topic 26 asks for a text analyzer. The main algorithm is: split the text into words, count words and letters, check palindromes, find the longest words, and sort words by how often they appear.

## Algorithm

1. Read text from input or from a file.
2. Walk through each character. Letters go into the current word. Other characters end the word.
3. Count each word in a dictionary and put the pairs into a table.
4. Count each letter in a dictionary.
5. Check a word as a palindrome by comparing the first and last letters, then the inner part.
6. Find the maximum word length and print every word of that length.
7. Sort the table with bubble sort, from the largest count to the smallest.
8. Search for a word with a linear scan.

## Course topics

| Course topic | Where it is used |
| --- | --- |
| Variables, data types, operators | `text`, `choice`, `counts`, `current` in `main.py`, `text.py`, `analyzer.py` |
| if / elif / else, and, or, not | menu in `main()`, `sort_by_count()`, `show_palindromes()` |
| for and while, nested loops | `main()` while loop, nested `for` in `letter_counts()` and `sort_by_count()` |
| Functions with parameters and return | `get_words()`, `word_counts()`, `is_palindrome()`, `find_word()`, `sort_by_count()` |
| String processing | `Text.get_words()`, `lower()`, `isalpha()`, `" ".join(lines)` |
| Lists, including two-dimensional lists | word list in `get_words()`, table `[[word, count], ...]` in `make_table()` |
| Tuples, sets and dictionaries | dictionaries in `word_counts()` and `letter_counts()`, sets in `unique_words()`, tuple `info` in `show_word_freq()` |
| Manual sorting | `sort_by_count()` bubble sort. `sorted()` is used only as an alphabetical check |
| Manual searching | `find_word()` linear search |
| Recursive function | `is_palindrome()` with base case `len(word) <= 1` |
| Classes and objects | `Text` and `Analyzer`, each with `__init__`, attributes and methods |
| try / except and files with with | `ask_choice()` catches `ValueError`, `read_file()` catches `FileNotFoundError` and opens the file with `with` |

## How to run

```
python3 main.py
```

Choose 1 to type text, or 2 and enter `sample.txt`.

## Tests

### Test 1. Keyboard text

Input: enter `Anna civic radar hello` and `level noon cat`, then options 3, 4, 5, 6, 7 and search for `radar`.

Result: 7 words. Palindromes include anna, civic, radar, level, noon. Longest length is 5. Search finds radar at position 3.

### Test 2. Load sample.txt

Input: load `sample.txt`, then options 3, 5, 6, 7 and search for `programming`.

Result: file loaded, 37 words. `a` appears 4 times, `the` 3 times. Palindromes: anna, civic, radar, level. Longest words: palindromes, programming. Frequency sort starts with `a - 4`. Search finds programming at position 19.

### Test 3. Invalid menu input

Input: option 3 before any text, then `abc`, then `99`, then 9.

Result: `First enter or load text.` and `Enter a number from 1 to 9.` The program does not crash and then exits.

### Test 4. Missing file

Input: option 2, file name `missing.txt`, then 9.

Result: `File not found.` The program stays in the menu and exits normally.

### Test 5. Punctuation only

Input: `!!! ???`, then options 3, 5 and search for `hello`.

Result: 0 words. `No words found.`, `No palindromes.`, `Word not found.`

### Test 6. Repeated words

Input: `one two two three three three`, then sort by frequency, search `two`, search `missing`.

Result: `three - 3`, `two - 2`, `one - 1`. `two` is at position 2. `missing` is not found.

## Conclusion

The program completes the text analyzer task from start to finish. The user can enter text, load a file, view the analysis, and exit.
