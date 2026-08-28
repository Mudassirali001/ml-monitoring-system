import json
import time

def predict_with_logging(model, input_data: dict, tracker, logger) -> dict:
    tracker.log_request()
    request_id = f"req_{int(time.time() * 1000)}"
    start_time = time.time()

    # Log: Inbound Request
    logger.info(json.dumps({
        "event": "PREDICTION_REQUEST",
        "request_id": request_id,
        "input": input_data
    }))

    try:
        # Prediction
        raw_output = model.predict(input_data)
        prediction = raw_output["label"]
        confidence = raw_output["confidence"]

        # Track Latency & Confidence
        latency = time.time() - start_time
        tracker.log_latency(latency)
        tracker.log_confidence(confidence)

        # Log: Success
        logger.info(json.dumps({
            "event": "PREDICTION_SUCCESS",
            "request_id": request_id,
            "prediction": prediction,
            "confidence": round(confidence, 4),
            "latency_sec": round(latency, 4)
        }))

        # Alert/Warn: Low Confidence
        if confidence < 0.60:
            logger.warning(json.dumps({
                "event": "LOW_CONFIDENCE_WARNING",
                "request_id": request_id,
                "confidence": round(confidence, 4)
            }))

        return {"prediction": prediction, "confidence": confidence}

    except Exception as e:
        # Track Error & Latency
        latency = time.time() - start_time
        tracker.log_latency(latency)
        tracker.log_error()

        # Log: Error
        logger.error(json.dumps({
            "event": "PREDICTION_ERROR",
            "request_id": request_id,
            "error": str(e),
            "latency_sec": round(latency, 4)
        }))

        return {"prediction": None, "error": str(e)}