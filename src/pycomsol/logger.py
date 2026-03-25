import logging
import sys
import os

logger = logging.getLogger("pycomsol")

def setup_logger(level=logging.INFO, log_file="pycomsol.log"):
    logger.setLevel(level)
    
    # Create formatter
    formatter = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
    
    # Console handler
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(level)
    ch.setFormatter(formatter)
    
    # Clear existing handlers if setting up again
    if logger.handlers:
        logger.handlers.clear()
        
    logger.addHandler(ch)
        
    if log_file:
        os.makedirs(os.path.dirname(os.path.abspath(log_file)), exist_ok=True)
        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(level)
        fh.setFormatter(formatter)
        logger.addHandler(fh)
