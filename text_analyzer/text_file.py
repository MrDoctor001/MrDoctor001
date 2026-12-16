class TextFile:
    def __init__(self, path):
        self.path = path
        self.text = ""

    def load(self):
        try:
            with open(self.path, "r") as f:
                self.text = f.read()
        except FileNotFoundError:
            print("File not found")
            return False
        if self.text.strip() == "":
            print("File is empty")
            return False
        return True

    def save(self, path, lines):
        try:
            with open(path, "w") as f:
                for line in lines:
                    f.write(line + "\n")
            return True
        except OSError:
            print("Cannot save file")
            return False
