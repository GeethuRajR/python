class Chatbot:
    pass
class Medicalbot(Chatbot):
    def __init__(self,disease):
        self.disease=disease
    def respond(self):
        print(f"if you have a severe throat pain ,you have {self.disease}")

class Travelbot(Chatbot):
    def __init__(self,place):
        self.place=place
    def respond(self):
        print(f"If you want to see kava , you can visit {self.place}")

class Educationbot(Chatbot):
    def __init__(self,dept):
        self.dept=dept
    def respond(self):
        print(f"If you are interested in mathematics ,you can opt {self.dept}")

def print_respond(responses):
    responses.respond()

medical=Medicalbot("corona")
travel=Travelbot("palakkad")
education=Educationbot("dept of mathematics")

print_respond(medical)
print_respond(travel)
print_respond(education)
