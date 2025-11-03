# Simple predictor: moving average of recent wave heights
class WavePredictor:
    def __init__(self, window=5):
        self.window = window

    def predict(self, history):
        if len(history) == 0:
            return 0.0
        return sum(history[-self.window:]) / min(len(history), self.window)
