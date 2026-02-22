class string_reversal:
    def __init__(self, text):
        self.text = text
    def stringreverse(self):
        return self.text[::-1]
obj = string_reversal(input("Enter word : - "))
print(obj.stringreverse())