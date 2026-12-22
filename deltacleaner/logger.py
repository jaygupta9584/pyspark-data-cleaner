import logging

logger = logging.getLogger("deltacleaner") #Creates a logger instance.

logger.setLevel(logging.INFO) #WARNING, ERROR messages and above.

handler = logging.StreamHandler() #Print logs to the terminal.

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

handler.setFormatter(formatter)

logger.addHandler(handler)

# Example -  2026-07-14 10:00:00 | INFO | Removed duplicates