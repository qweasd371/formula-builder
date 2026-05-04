import re
class Formula:
    def __init__(self, value: str):
        self.value = str(value)

    def insert(self, units: dict):
        result = "" 
        for chap in self.value:
            if not(chap in "=-+/*^" or chap.isdecimal()):
                print(chap)
                for key in units.keys(): 
                    if chap == key:
                        result += units[key]
                        print(result)
                        break
                else:
                    result += chap
                    print(result)
            else:
                result += chap
                print(result)
        return result
    def __getitem__(self, key):
        return re.split(r"([+\-*/])", self.value)[key]

    def __str__(self):
        return self.value
