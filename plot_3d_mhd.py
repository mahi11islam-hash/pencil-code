import sys
import os

# Ensure the pencil-code python library is in the path
sys.path.append(os.path.abspath('python'))

import pencil as pc
import matplotlib.pyplot as plt
import numpy as np

def main():
    data_dir = 'my-3d-mhd/data'

    print(f"Reading data from {data_dir}...")
    try:
        # read.var() returns an object with the data cube
        var = pc.read.var(datadir=data_dir, trimall=True)
        print("Data successfully loaded!")
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # Check that required fields are present
    if not hasattr(var, 'lnrho') or not hasattr(var, 'ux'):
        print("Error: The variables 'lnrho' or 'ux' are missing from the data cube.")
        print(f"Available fields: {list(var.__dict__.keys())}")
        return

    # Extract a 2D slice for plotting.
    # Shape of arrays in python (via pc.read.var) is [z, y, x]
    # We will take a slice in the middle of the z-axis
    z_mid = var.lnrho.shape[0] // 2

    lnrho_slice = var.lnrho[z_mid, :, :]
    ux_slice = var.ux[z_mid, :, :]

    # Also grab the grid coordinates if available
    try:
        grid = pc.read.grid(datadir=data_dir, trim=True, quiet=True)
        x = grid.x
        y = grid.y
    except Exception:
        # Fallback to simple indices
        x = np.arange(lnrho_slice.shape[1])
        y = np.arange(lnrho_slice.shape[0])

    # Plot the results
    fig, axs = plt.subplots(1, 2, figsize=(12, 5))

    # Plot density
    im1 = axs[0].pcolormesh(x, y, lnrho_slice, shading='auto', cmap='viridis')
    axs[0].set_title(r"Log Density Slice ($\ln \rho$) at $z={}$".format(z_mid))
    axs[0].set_xlabel("x")
    axs[0].set_ylabel("y")
    fig.colorbar(im1, ax=axs[0])

    # Plot x-velocity
    im2 = axs[1].pcolormesh(x, y, ux_slice, shading='auto', cmap='coolwarm')
    axs[1].set_title(r"$U_x$ Velocity Slice at $z={}$".format(z_mid))
    axs[1].set_xlabel("x")
    axs[1].set_ylabel("y")
    fig.colorbar(im2, ax=axs[1])

    plt.tight_layout()
    output_file = "mhd_plot.png"
    plt.savefig(output_file)
    print(f"Plot saved to {output_file}")

if __name__ == "__main__":
    main()
