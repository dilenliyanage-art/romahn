class RommanNumeral:
    def __init__(self, number):
        self.number = number
    def convert(self):
        num = self.number
        roman = ""
        values = [
            (1000, "M"), (900, "CM"),
            (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"),
            (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"),
            (5, "V"), (4, "IV"),
            (1, "I")]
        for value, symbol in values:
            while num >= value:
                roman += symbol
                num -= value
        return roman
user_input = int(input("Enter a number: "))
converter = RommanNumeral(user_input)
print("Roman Nuumeral:", converter.convert())