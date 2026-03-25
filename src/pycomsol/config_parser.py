import yaml
from pydantic import BaseModel, ConfigDict
from typing import Any

class LoggingConfig(BaseModel):
    level: str = "INFO"
    file_path: str = "logs/simulation.log"

class DynamicParameters(BaseModel):
    # This allows arbitrary parameters to be parsed dynamically from YAML
    model_config = ConfigDict(extra='allow')

class PyComsolConfig(BaseModel):
    logging: LoggingConfig
    parameters: DynamicParameters

def load_config(config_path: str) -> PyComsolConfig:
    with open(config_path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    
    # Fallbacks if sections are missing
    if 'logging' not in data:
        data['logging'] = {}
    if 'parameters' not in data:
        data['parameters'] = {}
        
    return PyComsolConfig(**data)
