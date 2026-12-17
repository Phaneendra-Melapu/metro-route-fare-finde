'''class Station:
    def __init__(self, name, lines):
        self.name=name
        self.lines=list(lines)
    def __repr__(self):
        return f"Station({self.name!r},{self.lines!r})"
        '''

class Station:
    """One metro station: a name and the list of lines that stop here."""

    def __init__(self, name, lines):
        self.name = name
        # A station can belong to several lines, so we keep a list, not one string.
        self.lines = list(lines)

    def __repr__(self):
        return f"Station({self.name!r}, {self.lines!r})"
