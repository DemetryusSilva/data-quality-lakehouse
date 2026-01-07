import logging
import time
import json

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format='%(message)s'
)

def log_event(stage, status, records, duration):
    logging.info(json.dumps({
        "stage": stage,
        "status": status,
        "records": records,
        "duration_sec": duration
    }))
