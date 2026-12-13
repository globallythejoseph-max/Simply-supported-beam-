"""Simply supported beam under a uniformly distributed load (UDL).
Python version of simply_supported_beam_analysis.xlsx: computes support
reactions, shear force and bending moment, and plots the diagrams."""
import numpy as np
import matplotlib.pyplot as plt

L = 5.0      # span (m)
w = 10.0     # UDL intensity (kN/m)
dx = 0.1     # section interval (m)

Ra = Rb = w * L / 2
x = np.arange(0, L + dx / 2, dx)
V = Ra - w * x                    # shear force (kN)
M = Ra * x - w * x**2 / 2         # bending moment (kN.m)

print(f"Ra = {Ra:.2f} kN, Rb = {Rb:.2f} kN")
print(f"Max shear = {abs(V).max():.2f} kN (at supports)")
print(f"Max moment = {M.max():.2f} kN.m at x = {x[M.argmax()]:.2f} m  (wL^2/8 = {w*L**2/8:.2f})")

fig, (a1, a2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
a1.plot(x, V, color="tab:blue"); a1.fill_between(x, V, alpha=0.2)
a1.axhline(0, color="k", lw=0.8); a1.set_ylabel("Shear force (kN)"); a1.set_title("Shear Force Diagram")
a2.plot(x, M, color="tab:red"); a2.fill_between(x, M, alpha=0.2, color="tab:red")
a2.axhline(0, color="k", lw=0.8); a2.set_ylabel("Bending moment (kN·m)")
a2.set_xlabel("Distance from support A (m)"); a2.set_title("Bending Moment Diagram")
plt.tight_layout()
plt.savefig("images/sfd_bmd.png", dpi=150)
