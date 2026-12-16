def is_palindrome(word):
    if len(word) <= 1:
        return True
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])

def find_palindromes(words):
    found = []
    seen = set()
    for word in words:
        if len(word) > 1 and is_palindrome(word) and word not in seen:
            found.append(word)
            seen.add(word)
    return found

def find_longest(words):
    result = []
    max_len = 0
    for word in words:
        if len(word) > max_len:
            max_len = len(word)
    seen = set()
    for word in words:
        if len(word) == max_len and word not in seen:
            result.append(word)
            seen.add(word)
    return result

def make_pairs(freq):
    pairs = []
    for word in freq:
        pairs.append((word, freq[word]))
    return pairs

def sort_by_count(pairs):
    n = len(pairs)
    for i in range(n):
        for j in range(n - i - 1):
            if pairs[j][1] < pairs[j + 1][1] or (pairs[j][1] == pairs[j + 1][1] and pairs[j][0] > pairs[j + 1][0]):
                pairs[j], pairs[j + 1] = pairs[j + 1], pairs[j]
    return pairs
