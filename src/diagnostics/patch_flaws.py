import mph
import sys

def patch_model():
    client = mph.start()
    try:
        filepath = r"e:\zhaoyang\2026submerge\experiments\exp1_auto\ahmed_body.zh_CN.mph"
        print(f"Loading {filepath}...")
        model = client.load(filepath)
        
        print("--- 1. Fixing Velocity (Uin) & Density (rho0) ---")
        model.parameter('Uin', '15[m/s]')
        model.parameter('rho0', '1000[kg/m^3]')
        print("Updated Uin to 15 m/s and rho0 to 1000 kg/m^3.")
        
        print("--- 2. Fixing Tunnel Blockage Effect (blk1) ---")
        jm = model.java
        # Original size was {"2*L", "8*L", "2*L"}
        # Original pos was  {"-L", "-2*L", "-L"}
        # We widen it to 5L x 8L x 5L and re-center it at X=-2.5*L and Z=-2.5*L
        jm.component("comp1").geom("geom1").feature("blk1").set("size", ["5*L", "8*L", "5*L"])
        jm.component("comp1").geom("geom1").feature("blk1").set("pos", ["-2.5*L", "-2*L", "-2.5*L"])
        print("Expanded outer domain (blk1) to 5*L x 8*L x 5*L to eliminate wall blockage.")
        
        print("--- 3. Rebuilding Geometry and Mesh ---")
        print("Checking Geometry...")
        jm.component("comp1").geom("geom1").run()
        print("Geometry built successfully.")
        
        print("Checking Mesh...")
        jm.component("comp1").mesh("mesh1").run()
        print("Mesh built successfully.")
        
        out_path = r"e:\zhaoyang\2026submerge\experiments\exp1_auto\ahmed_body_fixed.mph"
        print(f"Saving patched model to {out_path}...")
        model.save(out_path)
        print("Patching Complete!")
        
    except Exception as e:
        print(f"Critical Error during patching: {e}")
    finally:
        client.disconnect()

if __name__ == "__main__":
    patch_model()
