# Rule-based hybrid controller using predicted wave height
class HybridController:
    def __init__(self):
        pass

    def decide_alpha(self, pred_H):
        # alpha fraction to allocate to OWC (0..1)
        if pred_H >= 2.0:
            return 0.8
        elif pred_H >= 1.0:
            return 0.5
        else:
            return 0.2
