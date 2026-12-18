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

'''
class Line:
    def __init__(self,name,stations):
        self.name=name
        self.stations=list(stations)

    def stop_names(self):
        return [station.name for station in self.stations]
    def __str__(self):
        return f"{self.name},"+"->".join(self.stop_names())

    def __repr__(self):
        return f"Line({self.name!r},{self.stations!r})"
        '''

class Station:
    """One metro station: a name and the list of lines that stop here."""

    def __init__(self, name, lines):
        self.name = name
        # A station can belong to several lines, so we keep a list, not one string.
        self.lines = list(lines)

    def __repr__(self):
        return f"Station({self.name!r}, {self.lines!r})"


class Line:
    """One metro line: a name and its stations in travel order."""

    def __init__(self, name, stations):
        self.name = name
        # The list order IS the travel order. Never sort it.
        self.stations = list(stations)

    def stop_names(self):
        return [station.name for station in self.stations]

    def __str__(self):
        return f"{self.name}: " + " -> ".join(self.stop_names())

    def __repr__(self):
        return f"Line({self.name!r}, {self.stations!r})"
