import numpy as np

class MLModel:
    def predict(self, data: dict) -> dict:
        # Simulate bad input error
        if data.get("feature_1") == -999:
            raise ValueError("Invalid feature value: -999 is not allowed!")

        # Simulate prediction and confidence score
        confidence = float(np.random.uniform(0.40, 0.99))
        label = "positive" if confidence > 0.50 else "negative"

        return {
            "label": label,
            "confidence": confidence
        }