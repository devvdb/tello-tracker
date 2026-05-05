# state_machine.py

SEARCH = "SEARCH"
TRACK = "TRACK"


class StateMachine:

    LOST_THRESHOLD = 10

    def __init__(self):
        self.state = SEARCH
        self.lost_counter = 0

    def update(self, detection):

        if detection.found:
            self.lost_counter = 0
            self.state = TRACK
        else:
            self.lost_counter += 1
            if self.lost_counter > self.LOST_THRESHOLD:
                self.state = SEARCH

        return self.state