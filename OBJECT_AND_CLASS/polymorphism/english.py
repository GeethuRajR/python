class Translator:
    pass
class English(Translator):
    def __init__(self,lang):
        self.lang=lang
    def translate(self):
        print(f"good morning in english is {self.lang}")

class German(Translator):
    def __init__(self,lang):
        self.lang=lang
    def translate(self):
        print(f"good morning in german is {self.lang}")

def print_translate(translates):
    translates.translate()

english=English("Good Morning")
german=German("Gutte Morgen")

print_translate(english)
print_translate(german)
