# Submarine Simulation Project

This project aims to automate and manage a high-fidelity submarine simulation workflow by orchestrating **COMSOL Multiphysics** through **Python** (via the `mph` library). It provides modular scripts to iteratively construct geometries, remesh, solve, and evaluate experimental data.

## Project Structure

*   `src/`: Reusable Python modules and standalone scripts (e.g., `pycomsol` automation toolkit).
*   `models/`: Source `.mph` models and geometries.
*   `tests/`: Unit and integration test suites for ensuring the robustness of the automation pipeline.
*   `data/`: Centralized storage for data pipelines.
    *   `raw/`: Initial geometries or parameters.
    *   `processed/`: Intermediary COMSOL models after experimental manipulations.
    *   `results/`: Exported plot outputs and evaluated data.
*   `notebooks/`: Jupyter Notebooks for data analysis, exploration, and plotting.
*   `exp1/` & `exp1_auto/`: Experimental sandboxes for specific simulation configurations or ad-hoc runs.

## Prerequisites & Installation

The project assumes the global **Anaconda Base environment** (`F:\ProgramData\anaconda3\python.exe`) is used. Ensure you have installed the required dependencies as outlined in `environment.yml`.

1.  **COMSOL Client**: A valid local installation of COMSOL Multiphysics is required.
2.  **Setup dependencies**:
    ```bash
    # using conda:
    conda env update -n base -f environment.yml
    
    # or manually using pip (if preferred):
    pip install mph numpy scipy matplotlib pytest jupyter
    ```

## Usage

*   **Automation Scripts**: Refer to `src/pycomsol/scripts/` to run CLI automation over your models (e.g., modifying parameters, remeshing, and solving).
*   **Running a Simulation**:
    ```bash
    python src/pycomsol/scripts/run_comsol.py -i models/base_model.mph -o experiments/exp1_auto/output.mph
    ```
