import mph
import argparse

def run_solver(input_mph, output_mph=None, study=None):
    """
    Execute COMSOL solvers and studies on a given model.
    """
    client = mph.start()
    try:
        model = client.load(input_mph)
        print("Checking studies...")
        studies = model.studies()
        print(f"Available studies: {studies}")
        
        if study:
            if study in studies:
                print(f"Solving study: {study}")
                model.solve(study)
            else:
                print(f"Error: Study '{study}' not found in the model.")
        else:
            print("Solving default study (or all active studies)...")
            model.solve()
            
        if output_mph:
            print(f"Saving model to {output_mph}")
            model.save(output_mph)
    finally:
        client.disconnect()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run COMSOL Solvers.")
    parser.add_argument("--input", "-i", required=True, help="Input .mph file path")
    parser.add_argument("--output", "-o", help="Output .mph file path")
    parser.add_argument("--study", help="Specific study to solve (by node name), if not given, solves the default one.")
    args = parser.parse_args()
    
    run_solver(args.input, args.output, args.study)
