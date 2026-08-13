# Create a parent class StringProcessor and override its process() method in the child class.
class StringProcessor:
    def process(self,string):
        return string

class Stringinherited(StringProcessor):
    def process(self,string):
        reverse_string = string[::-1]
        return reverse_string

object = Stringinherited()
print(object.process("vaishnavi"))
