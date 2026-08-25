import numpy as np
import sys
import os

if os.path.exists('../../python'):
    sys.path.append('../../python')
elif os.path.exists('python'):
    sys.path.append('python')

import pencil as pc

datadir = 'data' if os.path.exists('data') else 'samples/1d-tests/kim_riemann_1b/data'
var = pc.read.var(datadir=datadir, trimall=True, magic=['bb'])

rho = np.exp(var.lnrho).squeeze()
ux = var.uu[0].squeeze()
uy = var.uu[1].squeeze()
uz = var.uu[2].squeeze()
bx = var.bb[0].squeeze()
by = var.bb[1].squeeze()
bz = var.bb[2].squeeze()

print("Extrema at t = 0.2:")
print(f"rho: {rho.min():.4f} to {rho.max():.4f}")
print(f"Bx:  {bx.min():.4f} to {bx.max():.4f}")
print(f"By:  {by.min():.4f} to {by.max():.4f}")
print(f"Bz:  {bz.min():.4f} to {bz.max():.4f}")
print(f"ux:  {ux.min():.4f} to {ux.max():.4f}")
print(f"uy:  {uy.min():.4f} to {uy.max():.4f}")
print(f"uz:  {uz.min():.4f} to {uz.max():.4f}")
