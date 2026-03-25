---
name: pycomsol
description: Automate COMSOL Multiphysics simulations using Python via the MPh library.
---
# pycomsol Skill

This skill provides references, explicit helper scripts, and instructions for automating COMSOL Multiphysics simulations using Python. The open-source `mph` library is used to wrap the COMSOL Java API to enable programmatic execution.

## Prerequisites
1. **COMSOL Multiphysics**: Installed on the local machine.
2. **Python Environment**: Ensure you have Python installed.
3. **MPh Library**: Install via pip (`pip install mph`).

## Core Capability Scripts
We provide 5 specialized command-line scripts located in the `scripts/` directory to handle all major lifecycle stages of a COMSOL model:

1. **`client_manager.py`**: Start a client, load a `.mph` model, or save it to a new path.
   - Example: `python client_manager.py -i input.mph -o output.mph`
2. **`parameter_manager.py`**: Interrogate or change global parameters or variables inside a model.
   - Example: `python parameter_manager.py -i in.mph -o out.mph --set length=0.5[m] voltage=5[V]`
3. **`geometry_mesh.py`**: Automatically trigger the "Build All" sequence for Geometry, and generate the Mesh.
   - Example: `python geometry_mesh.py -i in.mph --no-mesh` (Builds only geometry)
4. **`solver.py`**: Programmatically run the solvers and simulation studies.
   - Example: `python solver.py -i in.mph --study "Study 1"`
5. **`evaluator.py`**: Evaluate Derived Values and trigger Export nodes.
   - Example: `python evaluator.py -i in.mph --evaluate max_temp --export table_1`

## Basic Usage Rules for the Agent
- Whenever the user asks to manipulate COMSOL (e.g., parameter sweep, mesh generation, evaluation), invoke the specialized tools in `scripts/`.
- Always prefer running COMSOL headlessly through these scripts to keep the process efficient.
- Use `python <script_name.py> -h` to inspect precise argument requirements.
