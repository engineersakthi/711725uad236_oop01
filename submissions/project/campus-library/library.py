class Library:
    def __init__(self, name):
        self.name = name
        self._items = []

    def add(self, item):
        self._items.append(item)

    def find(self, title):
        for item in self._items:
            if item.title == title:
                return item
        return None

    def report(self):
        lines = [self.name + ":"]

        for item in self._items:
            lines.append(
                f"- {item.describe()}, {item.loan_days()} days"
            )

        return "\n".join(lines)