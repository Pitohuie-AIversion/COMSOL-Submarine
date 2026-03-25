import os
import argparse
import itertools
from pycomsol.logger import logger, setup_logger
from pycomsol.config_parser import load_config
from pycomsol.scripts.run_comsol import automate_simulation

def generate_combinations(params_dict):
    """Generate a list of task parameters from a dictionary of lists."""
    keys = list(params_dict.keys())
    # Ensure all values are lists
    values_lists = [v if isinstance(v, list) else [v] for v in params_dict.values()]
    combinations = list(itertools.product(*values_lists))
    return [dict(zip(keys, combo)) for combo in combinations]

def run_batch(base_input_mph, output_dir, config_path):
    """Run a batch of COMSOL simulations based on a sweep configuration."""
    cfg = load_config(config_path)
    
    # Reconfigure logger
    log_level = cfg.logging.level
    log_file = cfg.logging.file_path
    import logging
    numeric_level = getattr(logging, log_level.upper(), logging.INFO)
    setup_logger(level=numeric_level, log_file=log_file)
    
    logger.info(f"Loaded batch sweep configuration from {config_path}")
    
    # Build sweep parameters
    base_params = cfg.parameters.model_dump()
    sweep_tasks = generate_combinations(base_params)
    
    logger.info(f"Generated {len(sweep_tasks)} combinations for batch simulation.")
    os.makedirs(output_dir, exist_ok=True)
    
    for i, task_params in enumerate(sweep_tasks):
        run_name = f"run_{i+1:03d}"
        output_mph = os.path.join(output_dir, f"{run_name}.mph")
        logger.info(f"--- Starting {run_name} / {len(sweep_tasks)} ---")
        logger.info(f"Parameters: {task_params}")
        
        # Overwrite cfg's dynamic structure purely for single simulation
        cfg.parameters = type('DynamicParams', (), {'model_dump': lambda: task_params})()
        
        try:
            automate_simulation(base_input_mph, output_mph, cfg)
        except Exception as e:
            logger.error(f"Batch {run_name} failed: {e}")
            
    logger.info("Batch execution completed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run batch parameter sweep in COMSOL.")
    parser.add_argument("--input", "-i", required=True, help="Base input .mph file path")
    parser.add_argument("--outdir", "-o", required=True, help="Output directory to store swept models")
    parser.add_argument("--config", "-c", required=True, help="Path to sweep config yaml")
    
    args = parser.parse_args()
    run_batch(args.input, args.outdir, args.config)
