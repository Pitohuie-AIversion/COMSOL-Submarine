# demo_usage.py
# 
# This file demonstrates how to use the `mph` library to interact with COMSOL.
# Before running this, assure `pip install mph` is executed and COMSOL is installed.

import mph

def main():
    print("Available COMSOL installations found by mph:", mph.discovery())
    
    # Start the client
    client = mph.start()
    print("Client started successfully.")
    
    # Example logic (commented out as it requires a real .mph file to run):
    '''
    # 1. Load your model
    model = client.load('your_model_file.mph')
    
    # 2. Extract and print all parameters
    print("Model parameters:")
    for name, value, description in model.parameters():
        print(f"  {name} = {value} ({description})")
        
    # 3. Change a parameter
    model.parameter('L', '15 [cm]')
    
    # 4. Mesh and compute
    model.mesh()
    model.solve()
    
    # 5. Evaluate a result (e.g. maximum temperature)
    max_T = model.evaluate('max_temp_derived_value_node_name')
    print(f"Max Temperature: {max_T}")
    
    # 6. Save the modified model
    model.save('your_model_file_optimized.mph')
    '''
    
    # Disconnect when done
    client.disconnect()
    print("Client disconnected.")

if __name__ == '__main__':
    main()
