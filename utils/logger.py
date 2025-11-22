import logging


def custom_logger(loglevel = logging.DEBUG):
    logger = logging.getLogger(__name__)
    logger.setLevel(loglevel)

    if not logger.handlers:

        # console_handler = logging.StreamHandler()
        file_handler = logging.FileHandler("./reports/logfile.log")

        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(module)s - %(message)s", datefmt="%Y:%m:%d %I:%M:%S %p")

        # formatter1 = logging.Formatter("%(asctime)s - %(levelname)s", datefmt="%Y:%m:%d %I:%M:%S %p")

        # console_handler.setFormatter(formatter1)
        file_handler.setFormatter(formatter)

        # logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger
