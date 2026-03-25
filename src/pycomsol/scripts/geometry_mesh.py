import mph
import argparse

def build_geom_mesh(input_mph, output_mph=None, build_geom=True, build_mesh=True):
    """
    Automate the geometry building and mesh generation of a COMSOL model.
    """
    client = mph.start()
    try:
        model = client.load(input_mph)
        
        if build_geom:
            print("Building geometry...")
            # 'mph' model.build() will build the geometry sequence
            model.build()
            
        if build_mesh:
            print("Generating mesh...")
            model.mesh()
            
        if output_mph:
            print(f"Saving model to {output_mph}")
            model.save(output_mph)
    finally:
        client.disconnect()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build Geometry and Mesh.")
    parser.add_argument("--input", "-i", required=True, help="Input .mph file path")
    parser.add_argument("--output", "-o", help="Output .mph file path")
    parser.add_argument("--no-geom", action="store_true", help="Skip building geometry")
    parser.add_argument("--no-mesh", action="store_true", help="Skip building mesh")
    args = parser.parse_args()
    
    build_geom_mesh(args.input, args.output, not args.no_geom, not args.no_mesh)
