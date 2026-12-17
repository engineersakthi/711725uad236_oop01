from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self.copies = copies

    def describe(self):
        return f"{self.title} by {self.author} ({self.copies} available)"

    def loan_days(self):
        return 14

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))