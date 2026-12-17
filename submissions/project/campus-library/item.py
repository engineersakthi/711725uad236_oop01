class Item:
    def __init__(self, title, author, copies=3):
        self.title = title
        self.author = author
        self._copies = copies

    def borrow(self):
        if self._copies <= 0:
            return False

        self._copies -= 1
        return True

    def loan_days(self):
        return 14