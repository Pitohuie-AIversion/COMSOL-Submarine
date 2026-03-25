import mph
import argparse

def manage_client(input_mph, output_mph=None):
    """
    Start COMSOL client, load model and optionally save it.
    """
    client = mph.start()
    try:
        if input_mph:
            print(f"Loading {input_mph}...")
            model = client.load(input_mph)
            if output_mph:
                print(f"Saving to {output_mph}...")
                model.save(output_mph)
        else:
            print("Client started successfully. No model specified to load.")
    finally:
        client.disconnect()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Manage COMSOL Client and Models.")
    parser.add_argument("--input", "-i", help="Input .mph file path")
    parser.add_argument("--output", "-o", help="Output .mph file path to save")
    args = parser.parse_args()
    
    if not args.input and not args.output:
        print("Testing client connection only...")
    
    manage_client(args.input, args.output)
