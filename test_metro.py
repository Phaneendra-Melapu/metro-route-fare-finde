from metro import station_count
def test_station_count():
    assert station_count(["vjw","hyd","vzm"])==3

'''
from models import station
def test_station_multi_line():
    s=station("central",["red","blue"])
    assert s.name=="central"
    assert s.lines==["red","blue"]
    assert repr(s)=="station('central',['red'])"
    '''

from models import Station


def test_station_has_name_and_lines():
    s = Station("Central", ["Red", "Blue"])
    assert s.name == "Central"
    assert s.lines == ["Red", "Blue"]
    assert repr(s) == "Station('Central', ['Red', 'Blue'])"


def test_station_on_one_line():
    s = Station("Park", ["Green"])
    assert s.lines == ["Green"]


'''

from models import Station,Line
def make_line(self):
    return Line("Red",[Station("Zoo",["Red"]),Station("Park",["Red"]),Station("Airport",["Red"])])

def test_line_name(self):
    assert make_line().name=="Red"

def test_stops_keep_travel_order():
    assert make_line().stop_names()==["Zoo","Park","Airport"]

def test_line_prints_stops_in_order():
    assert str(make_line())=="Red: Zoo -> Park -> Airport"

    '''
from models import Station, Line


def make_line():
    # Deliberately NOT alphabetical: Zoo comes first.
    return Line("Red", [Station("Zoo", ["Red"]), Station("Park", ["Red"]), Station("Airport", ["Red"])])


def test_line_name():
    assert make_line().name == "Red"


def test_stops_keep_travel_order():
    assert make_line().stop_names() == ["Zoo", "Park", "Airport"]


def test_line_prints_stops_in_order():
    assert str(make_line()) == "Red: Zoo -> Park -> Airport"
