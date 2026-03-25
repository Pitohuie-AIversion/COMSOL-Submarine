import mph
import os
import argparse
import time
import logging

from pycomsol.logger import logger, setup_logger
from pycomsol.config_parser import load_config
from pycomsol.tracker import record_run
from pycomsol.resilience import retry

@retry(tries=3, delay=5)
def load_comsol_model(client, input_mph):
    logger.info(f"Loading model: {input_mph}")
    return client.load(input_mph)

@retry(tries=3, delay=10)
def mesh_and_solve(model):
    logger.info("Remeshing and solving the model...")
    model.mesh()
    model.solve()

def automate_simulation(input_mph, output_mph, config):
    """
    Automate a COMSOL simulation by modifying parameters and resolving.
    """
    if not os.path.exists(input_mph):
        logger.error(f"Input file not found: {input_mph}")
        raise FileNotFoundError(f"Input file not found: {input_mph}")

    logger.info("Starting COMSOL client...")
    start_time = time.time()
    
    client = mph.start()
    params = config.parameters.model_dump()
    
    try:
        model = load_comsol_model(client, input_mph)
        
        # Update parameters from config
        for name, value in params.items():
            logger.info(f"Updating parameter '{name}' to '{value}'")
            try:
                model.parameter(name, str(value))
            except Exception as e:
                logger.warning(f"Could not set parameter {name}: {e}")
                
        mesh_and_solve(model)
        
        # Save output
        logger.info(f"Saving solved model to: {output_mph}")
        model.save(output_mph)
        
    finally:
        logger.info("Disconnecting client...")
        client.disconnect()
        
    duration = time.time() - start_time
    logger.info(f"Simulation completed in {duration:.2f} seconds.")
    return params, duration

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Automate a COMSOL Simulation.")
    parser.add_argument("--input", "-i", required=True, help="Input .mph file path")
    parser.add_argument("--output", "-o", required=True, help="Output .mph file path")
    parser.add_argument("--config", "-c", default="config.yaml", help="Path to configuration yaml")
    
    args = parser.parse_args()
    
    try:
        cfg = load_config(args.config)
    except Exception as e:
        print(f"Failed to load or validate configuration: {e}")
        exit(1)
        
    log_level = cfg.logging.level
    log_file = cfg.logging.file_path
    
    numeric_level = getattr(logging, log_level.upper(), logging.INFO)
    setup_logger(level=numeric_level, log_file=log_file)
    
    logger.info(f"Loaded configuration from {args.config}")
    
    try:
        used_params, total_time = automate_simulation(args.input, args.output, cfg)
        tracker_path = "data/results/experiment_log.csv"
        record_run(tracker_path, os.path.basename(__file__), used_params, args.output, total_time)
        logger.info(f"Run recorded to {tracker_path}")
    except Exception as e:
        logger.error(f"Simulation failed: {e}")
