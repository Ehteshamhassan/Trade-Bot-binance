import os
import logging
from logging.handlers import RotatingFileHandler

def setup_logger(log_file="bot_execution.log"):
    
    #Dual-output logger that writes to both the console and a .log file.
    #RotatingFileHandler --> to keep log files from getting too large.

    # Create a logs directory 
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_path = os.path.join(log_dir, log_file)

    # Get the main logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Prevent adding multiple handlers 
    if logger.handlers:
        return logger

    #Format for the logs
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    #Prints to your terminal
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File Handler (Saves to logs/bot_execution.log)
    # maxBytes=5000000 (5MB), backupCount=3 #Keeps 3 backups before deleting the oldest
    file_handler = RotatingFileHandler(
        log_path, maxBytes=5_000_000, backupCount=3, encoding="utf-8"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger