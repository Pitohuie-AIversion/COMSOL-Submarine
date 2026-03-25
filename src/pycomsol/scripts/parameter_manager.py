import mph
import argparse

def manage_parameters(input_mph, output_mph=None, set_params=None, list_params=False):
    """
    List and configure parameters inside a COMSOL model.
    """
    client = mph.start()
    try:
        model = client.load(input_mph)
        
        if list_params:
            print("--- Global Parameters ---")
            for name, value, description in model.parameters():
                print(f"  {name}: {value}  ({description})")
                
        if set_params:
            for pair in set_params:
                if '=' in pair:
                    name, val = pair.split('=', 1)
                    print(f"Setting parameter {name} -> {val}")
                    model.parameter(name, val)
                else:
                    print(f"Warning: parameter pair '{pair}' must contain '='. Skipping.")
                
        if output_mph:
            print(f"Saving model to {output_mph}")
            model.save(output_mph)
    finally:
        client.disconnect()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Manage COMSOL Parameters.")
    parser.add_argument("--input", "-i", required=True, help="Input .mph file path")
    parser.add_argument("--output", "-o", help="Output .mph file path")
    parser.add_argument("--list", "-l", action="store_true", help="List all parameters")
    parser.add_argument("--set", "-s", nargs='+', help="Set parameters in format NAME=VALUE (e.g. L=5[cm])")
    args = parser.parse_args()
    
    manage_parameters(args.input, args.output, args.set, args.list)
