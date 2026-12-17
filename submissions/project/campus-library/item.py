from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @abstractmethod
    def describe(self):
        ...

    @abstractmethod
    def loan_days(self):
        ...