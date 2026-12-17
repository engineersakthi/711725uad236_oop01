def lend(self, title, member):
    item = self.find(title)

    if item is None:
        raise LibraryError(f"No book called {title}")

    if not member.can_borrow():
        raise LimitReachedError(
            f"{member.name} has reached the limit of {member.limit}"
        )

    if not item.borrow():
        raise NotAvailableError(f"{title} is not available")

    member.record(item)

    return Loan(title, member.name, item.loan_days())