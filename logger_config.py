import logging

def setup_logger(log_file="model_serving.log"):
    logger = logging.getLogger("ML_Pipeline")
    logger.setLevel(logging.INFO)

    # Prevent adding duplicate handlers if re-run
    if not logger.handlers:
        # File Handler (Save logs to file)
        file_handler = logging.FileHandler(log_file)
        file_formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        file_handler.setFormatter(file_formatter)

        # Stream Handler (Print logs to terminal)
        stream_handler = logging.StreamHandler()
        stream_formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        stream_handler.setFormatter(stream_formatter)

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)

    return logger