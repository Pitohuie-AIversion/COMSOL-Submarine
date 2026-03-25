import os
import csv
from datetime import datetime
from typing import Dict, Any

def record_run(tracker_path: str, script_name: str, params: Dict[str, Any], output_path: str, duration: float):
    """
    Appends a new simulation run record to a central CSV tracker.
    """
    os.makedirs(os.path.dirname(os.path.abspath(tracker_path)), exist_ok=True)
    file_exists = os.path.exists(tracker_path)
    
    params_str = str(params)
    
    with open(tracker_path, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['timestamp', 'script', 'output_model', 'duration_s', 'parameters'])
        
        writer.writerow([
            datetime.now().isoformat(),
            script_name,
            output_path,
            f"{duration:.2f}",
            params_str
        ])
