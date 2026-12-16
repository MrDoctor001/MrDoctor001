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
