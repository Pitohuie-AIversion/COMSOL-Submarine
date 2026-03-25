import mph
import argparse

def evaluate_results(input_mph, evaluate=None, export=None):
    """
    Extract data, evaluate derived values, and trigger export nodes in COMSOL.
    """
    client = mph.start()
    try:
        model = client.load(input_mph)
        
        if evaluate:
            print("--- Evaluating Derived Values ---")
            # Usually derived values are grouped in model.evaluations() 
            # or directly evaluated via model.evaluate(node_name)
            for eval_node in evaluate:
                try:
                    val = model.evaluate(eval_node)
                    print(f"  [{eval_node}]: {val}")
                except Exception as e:
                    print(f"  [{eval_node}]: Evaluation failed - {e}")
                
        if export:
            print("--- Exporting Results ---")
            exports = model.exports()
            print(f"Available export nodes: {exports}")
            for export_node in export:
                if export_node in exports:
                    # Exporting to default filename path based on export node settings, 
                    # or overriding with out_file
                    out_file = f"{export_node.replace(' ', '_')}_output.txt"
                    print(f"  Triggering Export [{export_node}] to {out_file}...")
                    try:
                        model.export(export_node, out_file)
                    except Exception as e:
                        print(f"  Failed exporting {export_node}: {e}")
                else:
                    print(f"  Warning: Export node '{export_node}' not found.")
    finally:
        client.disconnect()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate and Export COMSOL Results.")
    parser.add_argument("--input", "-i", required=True, help="Input .mph file path")
    parser.add_argument("--evaluate", "-e", nargs='+', help="Derived Value node names to evaluate")
    parser.add_argument("--export", "-x", nargs='+', help="Export node names to execute")
    args = parser.parse_args()
    
    evaluate_results(args.input, args.evaluate, args.export)
