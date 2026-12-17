def __len__(self):
    return len(self._items)

def __contains__(self, title):
    return self.find(title) is not None

def __iter__(self):
    return iter(self._items)