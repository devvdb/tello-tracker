# tests/test_state_machine.py

from state_machine import StateMachine, SEARCH, TRACK
from models import Detection

def test_search_to_track_transition():
    sm = StateMachine()

    detection = Detection(found=True)

    state = sm.update(detection)

    assert state == TRACK