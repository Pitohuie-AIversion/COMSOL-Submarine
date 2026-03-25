import mph
import sys

def inspect_geometry():
    filepath = r"e:\zhaoyang\2026submerge\experiments\exp1_auto\ahmed_body.zh_CN.mph"
    client = mph.start()
    try:
        model = client.load(filepath)
        print("======== GEOMETRY FEATURES ========")
        print(f"MODEL: {filepath}")
        
        java_model = model.java
        geom_tags = java_model.geom().tags()
        
        for geom in geom_tags:
            print(f"\n[Geometry Node]: {geom}")
            feat_tags = java_model.geom(geom).feature().tags()
            for feat in feat_tags:
                try:
                    feat_obj = java_model.geom(geom).feature(feat)
                    feat_type = feat_obj.getType()
                    feat_name = feat_obj.name()
                    
                    prop_str = ""
                    try:
                        if feat_type == "Block":
                            size = feat_obj.get("size")
                            prop_str = f" [Size: {list(size)}]"
                        elif feat_type == "Cylinder":
                            r = feat_obj.get("r")
                            h = feat_obj.get("h")
                            prop_str = f" [Radius: {r}, Height: {h}]"
                        elif feat_type == "Sphere":
                            r = feat_obj.get("r")
                            prop_str = f" [Radius: {r}]"
                    except:
                        pass
                        
                    print(f"  |- {feat} ({feat_type}): {feat_name}{prop_str}")
                except Exception as e:
                    print(f"  |- {feat}: Could not extract details ({e})")
                    
        print("====================================")
    except Exception as e:
        print(f"Error inspecting geometry: {e}")
    finally:
        client.disconnect()

if __name__ == "__main__":
    inspect_geometry()
