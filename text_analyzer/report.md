# Text analyzer

Course: Algorithmization and Programming Languages
Team: Мейрамбек, Дияр, Арнур
Group: ________
Topic 26: Text analyzer

## Problem

The program reads text from the keyboard or from a file and shows:
- word frequencies
- letter frequencies
- palindromes
- longest words
- words sorted by frequency
- a search for one word

## Algorithm

1. Load text from a file or from input.
2. Split the text into lines, then into words. Keep only letters and make them lowercase.
3. Count how many times each word and each letter appears.
4. Check palindromes with a recursive function.
5. Find the longest words.
6. Sort unique words by frequency with bubble sort.
7. Search for a word with linear search.
8. Show the menu until the user chooses Exit.

Pseudocode:

```
load text
words = clean and split text
count words and letters
while user does not choose 0:
    show menu
    if choice is analysis:
        show the needed result
```

## Work split

Мейрамбек defends `main.py` and `text_file.py`.
He shows the menu, reads the choice, loads a file, handles empty input, missing files, and saving results.

Дияр defends `analyzer.py`.
He shows how text is cleaned, how words are stored in a two-dimensional list by lines, how frequencies are counted, and how a word is searched.

Арнур defends `analysis.py`.
He shows the recursive palindrome check, the longest-word search, and the manual sort by frequency.

## Course topics in the code

| Course topic | Where it is used |
| --- | --- |
| Variables, types, operators | counters, strings, dictionaries in all modules |
| if / elif / else, and / or / not | menu in `main.py`, palindrome and sort conditions |
| for and while, nested loops | menu loop in `main.py`, bubble sort in `sort_by_count` |
| Functions with parameters and return | `split_words`, `count_items`, `find_word`, `is_palindrome` |
| String processing | `clean_word`, `lower`, `isalpha`, `split` |
| Lists, two-dimensional lists | `words`, `table` in `Analyzer.prepare` |
| Tuples, sets, dictionaries | pairs in `make_pairs`, `seen` sets, frequency dicts |
| Manual sorting | `sort_by_count` bubble sort |
| Manual searching | `find_word` linear search |
| Recursion | `is_palindrome` |
| Classes and objects | `TextFile`, `Analyzer` |
| try / except and files with with | `TextFile.load`, `TextFile.save` |

## Tests

1. Load `sample.txt`, then show frequencies, palindromes, longest words, and sorted words. Palindromes include level, noon, radar, civic. Longest word is programming.
2. Type `Anna saw a civic civic level.` Palindromes: anna, civic, level. civic count is 2.
3. Type `cat dog bird`. Result: No palindromes.
4. Choose analysis before loading text. Result: Load text first.
5. Load `missing.txt` and `empty.txt`, type a wrong menu number, type only punctuation. The program prints a message and keeps working.
6. Search for `hello` in `sample.txt`. Found at position 12, count 2. Search for `xyz`: Word not found.
7. Save results to `out.txt`. The file contains frequencies, palindromes, and the longest word.

## How to run

```
cd text_analyzer
python3 main.py
```

## Conclusion

The program analyzes text from start to finish and then exits on choice 0. Each student can explain his own files and the common algorithm.
