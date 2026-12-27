import os
import argparse
import itertools
from math import prod
from pycomsol.logger import logger, setup_logger
from pycomsol.config_parser import DynamicParameters, load_config


def _axes(params_dict):
    return [v if isinstance(v, list) else [v] for v in params_dict.values()]


def iter_combinations(params_dict):
    """Stream combinations in YAML key order without materializing the product."""
    for values in itertools.product(*_axes(params_dict)):
        yield dict(zip(params_dict, values))


def generate_combinations(params_dict):
    """Retain the list-returning API for callers that need random access."""
    return list(iter_combinations(params_dict))


def iter_configs(cfg):
    for params in iter_combinations(cfg.parameters.model_dump()):
        yield cfg.model_copy(update={"parameters": DynamicParameters.model_validate(params)})


def run_batch(base_input_mph, output_dir, config_path):
    """Run a batch of COMSOL simulations based on a sweep configuration."""
    from pycomsol.scripts.run_comsol import automate_simulation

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
    total = prod(map(len, _axes(base_params)))
    
    logger.info(f"Generated {total} combinations for batch simulation.")
    os.makedirs(output_dir, exist_ok=True)
    
    for i, task_cfg in enumerate(iter_configs(cfg)):
        run_name = f"run_{i+1:03d}"
        output_mph = os.path.join(output_dir, f"{run_name}.mph")
        logger.info(f"--- Starting {run_name} / {total} ---")
        logger.info(f"Parameters: {task_cfg.parameters.model_dump()}")
        
        try:
            automate_simulation(base_input_mph, output_mph, task_cfg)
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
