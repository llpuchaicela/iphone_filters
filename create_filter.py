import numpy as np

size = 17

with open("travel_soft.cube", "w") as f:
    f.write('TITLE "Travel Soft"\n')
    f.write(f"LUT_3D_SIZE {size}\n\n")

    for b in range(size):
        for g in range(size):
            for r in range(size):

                rf = r / (size - 1)
                gf = g / (size - 1)
                bf = b / (size - 1)

                # Travel aesthetic look
                rf = min(rf * 1.05 + 0.02, 1.0)
                gf = min(gf * 1.02 + 0.01, 1.0)
                bf = min(bf * 0.92, 1.0)

                # matte effect
                rf = rf * 0.92 + 0.04
                gf = gf * 0.92 + 0.04
                bf = bf * 0.92 + 0.04

                f.write(f"{rf:.6f} {gf:.6f} {bf:.6f}\n")

print("LUT creada correctamente: travel_soft.cube")