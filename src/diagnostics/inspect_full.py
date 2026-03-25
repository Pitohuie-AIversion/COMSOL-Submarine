import mph
import sys

def full_inspection(filepath):
    client = mph.start()
    try:
        model = client.load(filepath)
        jm = model.java
        print("======== FULL MPH INSPECTION ========")
        print(f"FILE: {filepath}")
        
        print("\n=== 1. PARAMETERS ===")
        try:
            for p in model.parameters():
                print(p)
        except Exception as e:
            print("Failed parameters:", e)
            
        print("\n=== 2. GEOMETRY ===")
        try:
            for g in jm.geom().tags():
                print(f"Geometry: {g}")
                for f in jm.geom(g).feature().tags():
                    print(f"  - {f} ({jm.geom(g).feature(f).getType()}): {jm.geom(g).feature(f).name()}")
        except Exception as e:
            print("Failed geometry:", e)
                
        print("\n=== 3. MATERIALS ===")
        try:
            for m in jm.material().tags():
                print(f"Material: {m} ({jm.material(m).name()})")
        except Exception as e:
            print("Failed materials:", e)
            
        print("\n=== 4. PHYSICS & BOUNDARY CONDITIONS ===")
        try:
            for p in jm.physics().tags():
                phys = jm.physics(p)
                print(f"Physics: {p} ({phys.getType()})")
                for f in phys.feature().tags():
                    print(f"  - {f} ({phys.feature(f).getType()}): {phys.feature(f).name()}")
        except Exception as e:
            print("Failed physics:", e)
                
        print("\n=== 5. MESHES ===")
        try:
            for m in jm.mesh().tags():
                print(f"Mesh: {m}")
                for f in jm.mesh(m).feature().tags():
                    print(f"  - {f} ({jm.mesh(m).feature(f).getType()}): {jm.mesh(m).feature(f).name()}")
        except Exception as e:
            print("Failed meshes:", e)
                
        print("\n=== 6. STUDIES & SOLVERS ===")
        try:
            for s in jm.study().tags():
                print(f"Study: {s}")
                for f in jm.study(s).feature().tags():
                    print(f"  - Step: {f} ({jm.study(s).feature(f).getType()})")
        except Exception as e:
            print("Failed studies:", e)
                
        print("\n=== 7. EVALUATIONS (RESULTS) ===")
        try:
            if hasattr(jm.result(), 'numerical'):
                for n in jm.result().numerical().tags():
                    print(f"Numerical: {n} ({jm.result().numerical(n).getType()}): {jm.result().numerical(n).name()}")
        except Exception as e:
            print("Failed numerical evaluations:", e)
            
        print("\n=====================================")
        
    except Exception as e:
        print(f"Critical Error: {e}")
    finally:
        client.disconnect()

if __name__ == "__main__":
    full_inspection(r"e:\zhaoyang\2026submerge\experiments\exp1_auto\ahmed_body.zh_CN.mph")
