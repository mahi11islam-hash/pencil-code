import numpy as np
import matplotlib.pyplot as plt
import sys
import os

# Allow script to be run from experiment dir or parent dir
if os.path.exists('../../python'):
    sys.path.append('../../python')
elif os.path.exists('python'):
    sys.path.append('python')

import pencil as pc

# Allow script to be run from experiment dir or parent dir
datadir = 'data' if os.path.exists('data') else 'samples/1d-tests/kim_riemann_1c/data'
var = pc.read.var(datadir=datadir, trimall=True, magic=['bb'])

rho = np.exp(var.lnrho).squeeze()
ux = var.uu[0].squeeze()
uy = var.uu[1].squeeze()
uz = var.uu[2].squeeze()
bx = var.bb[0].squeeze()
by = var.bb[1].squeeze()
bz = var.bb[2].squeeze()
x = var.x

print("Extrema at t = 0.2:")
print(f"rho: {rho.min():.4f} to {rho.max():.4f}")
print(f"Bx:  {bx.min():.4f} to {bx.max():.4f}")
print(f"By:  {by.min():.4f} to {by.max():.4f}")
print(f"Bz:  {bz.min():.4f} to {bz.max():.4f}")
print(f"ux:  {ux.min():.4f} to {ux.max():.4f}")
print(f"uy:  {uy.min():.4f} to {uy.max():.4f}")
print(f"uz:  {uz.min():.4f} to {uz.max():.4f}")

plt.figure(figsize=(10, 8))
plt.subplot(3, 2, 1)
plt.plot(x, rho)
plt.title('rho')
plt.subplot(3, 2, 2)
plt.plot(x, ux)
plt.title('ux')
plt.subplot(3, 2, 3)
plt.plot(x, by)
plt.title('By')
plt.subplot(3, 2, 4)
plt.plot(x, bz)
plt.title('Bz')
plt.subplot(3, 2, 5)
plt.plot(x, uy)
plt.title('uy')
plt.subplot(3, 2, 6)
plt.plot(x, uz)
plt.title('uz')
plt.tight_layout()
plt.savefig('kim_1c_verify.png')
