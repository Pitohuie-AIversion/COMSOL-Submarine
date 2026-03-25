import mph
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python inspect_mph.py <path_to_mph>")
        return

    filepath = sys.argv[1]
    client = mph.start()
    try:
        model = client.load(filepath)
        print(f"======== MPH INSPECTION ========")
        print(f"FILE: {filepath}")
        print(f"NAME: {model.name()}")
        
        print("\n--- PARAMETERS ---")
        try:
            for p in model.parameters():
                print(p)
        except Exception as e:
            print(f"Failed to load parameters: {e}")
            
        print("\n--- GEOMETRY ---")
        try:
            print(model.geometries())
        except Exception as e:
            print(e)
            
        print("\n--- MATERIALS ---")
        try:
            print(model.materials())
        except Exception as e:
            print(e)
            
        print("\n--- PHYSICS ---")
        try:
            print(model.physics())
        except Exception as e:
            print(e)
            
        print("\n--- MESHES ---")
        try:
            print(model.meshes())
        except Exception as e:
            print(e)
            
        print("\n--- STUDIES ---")
        try:
            print(model.studies())
        except Exception as e:
            print(e)
            
        print("\n--- EVALUATIONS ---")
        try:
            print(model.evaluations())
        except Exception as e:
            print(e)

        print("\n--- EXPORTS ---")
        try:
            print(model.exports())
        except Exception as e:
            print(e)
            
        print("\n--- PLOTS ---")
        try:
            print(model.plots())
        except Exception as e:
            print(e)
            
        print("================================")
    except Exception as e:
        print(f"Error loading and inspecting model: {e}")
    finally:
        client.disconnect()

if __name__ == '__main__':
    main()
