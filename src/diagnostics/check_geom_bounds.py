import mph
import traceback

def check_geometry():
    client = mph.start()
    filepath = r"e:\zhaoyang\2026submerge\models\submarine_target_strength.zh_CN.mph"
    try:
        model = client.load(filepath)
        jm = model.java
        print(f"======== SUBMARINE GEOMETRY METRICS ========")
        print(f"File: {filepath}")
        
        geom = jm.geom("geom1")
        geom.run()
        
        num_dom = geom.getNDomains()
        num_bnd = geom.getNBoundaries()
        num_edg = geom.getNEdges()
        num_vtx = geom.getNVertices()
        
        print(f"--- Topology ---")
        print(f"Domains (Solid/Fluid Regions): {num_dom}")
        print(f"Boundaries (Faces): {num_bnd}")
        print(f"Edges: {num_edg}")
        print(f"Vertices: {num_vtx}")
        
        # Measure Bounding Box Volume (If applicable)
        try:
            print("--- Dimensions (from bounds) ---")
            geom.measure().selection().init(3)
            geom.measure().selection().all()
            bbox = geom.measure().getBoundingBox()
            print(f"Bounding Box [xmin, xmax, ymin, ymax, zmin, zmax]: {list(bbox)}")
            vol = geom.measure().getVolume()
            print(f"Calculated Total Target Volume: {vol} m^3")
        except Exception as e:
            print(f"Could not calculate 3D volume (maybe it's a shell/surface model?): {e}")
            try:
                geom.measure().selection().init(2)
                geom.measure().selection().all()
                area = geom.measure().getArea()
                print(f"Calculated Total Surface Area: {area} m^2")
            except Exception as e2:
                pass
                
        print("============================================")
        
    except Exception as e:
        print(f"Error: {e}")
        traceback.print_exc()
    finally:
        client.disconnect()

if __name__ == "__main__":
    check_geometry()
