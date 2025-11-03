# Oscillating Water Column model (simple quadratic relation)
class OscillatingWaterColumn:
    def __init__(self, k1=30.0):
        self.k1 = k1

    def produce(self, H):
        return max(0.0, self.k1 * (H**2))
