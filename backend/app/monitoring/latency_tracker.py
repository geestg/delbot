import time


class LatencyTracker:

    def __init__(self):

        self.start_time = None

    def start(self):

        self.start_time = time.time()

    def stop(self):

        end = time.time()

        return round(
            end - self.start_time,
            3
        )