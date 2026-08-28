class ModelMetricsTracker:
    def __init__(self):
        self.latencies = []
        self.confidences = []
        self.total_requests = 0
        self.total_errors = 0

    def log_latency(self, duration_sec: float):
        self.latencies.append(duration_sec)

    def log_confidence(self, confidence: float):
        self.confidences.append(confidence)

    def log_error(self):
        self.total_errors += 1

    def log_request(self):
        self.total_requests += 1

    def get_error_rate(self) -> float:
        if self.total_requests == 0:
            return 0.0
        return self.total_errors / self.total_requests

    def get_avg_latency(self) -> float:
        if not self.latencies:
            return 0.0
        return sum(self.latencies) / len(self.latencies)

    def get_avg_confidence(self) -> float:
        if not self.confidences:
            return 0.0
        return sum(self.confidences) / len(self.confidences)

    def summary(self) -> dict:
        return {
            "total_requests": self.total_requests,
            "avg_latency_sec": round(self.get_avg_latency(), 4),
            "avg_confidence": round(self.get_avg_confidence(), 4),
            "error_rate": round(self.get_error_rate(), 4),
        }