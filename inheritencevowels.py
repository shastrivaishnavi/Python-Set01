#Create a parent class StringAnalyzer and a child class VowelCounter. Count the vowels without using count().


class StringAnalyzer:
    def __init__(self,string):
        self.string = string

class Vowelcounter(StringAnalyzer):
    def vowelcounter(self,string):
        vowels = "aeiouAEIOU"
        count = 0
        for i in string:
                if i in vowels:
                    count +=1
        print(count)

object = Vowelcounter("Thisistest")
object.vowelcounter("Thisistest")
