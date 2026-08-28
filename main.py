from logger_config import setup_logger
from tracker import ModelMetricsTracker
from model import MLModel
from pipeline import predict_with_logging

def main():
    # 1. Initialize Logger, Tracker, and Model
    logger = setup_logger()
    tracker = ModelMetricsTracker()
    model = MLModel()

    print("🚀 Starting Model Inference Pipeline...\n")

    # 2. Dummy Test Inputs (Ek sample intentionally invalid hai)
    sample_inputs = [
        {"feature_1": 5.2, "feature_2": 3.1},
        {"feature_1": 1.0, "feature_2": 8.7},
        {"feature_1": -999, "feature_2": 2.0},  # <-- This will trigger an error
        {"feature_1": 7.4, "feature_2": 6.5},
        {"feature_1": 0.3, "feature_2": 0.1},
    ]

    # 3. Process requests
    for inp in sample_inputs:
        predict_with_logging(model, inp, tracker, logger)

    # 4. Display Metrics Summary Report
    print("\n" + "=" * 50)
    print("📊  FINAL MODEL PERFORMANCE REPORT")
    print("=" * 50)
    summary = tracker.summary()
    for key, value in summary.items():
        print(f"  {key:20s} : {value}")
    print("=" * 50)

if __name__ == "__main__":
    main()