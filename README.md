# First-Principles LiF Band Structure

Minimal plane-wave pseudopotential scaffold for a LiF band-structure portfolio
project.

## Result

`src/lif_bands.py` builds a simple two-atom rock-salt-inspired potential in a
plane-wave basis and plots illustrative bands along a one-dimensional k-path.
It is not a production DFT code; the point is to show the numerical pieces that
lead into real first-principles workflows: reciprocal vectors, Hamiltonian
assembly, diagonalization, and band plotting.

## Run

```bash
pip install numpy matplotlib
python src/lif_bands.py
```

The script writes `results/lif_bands.png`.
