# %% [markdown]
# # Example notebook
# Paired with an untracked `.ipynb` via jupytext; this `.py` file is the source
# of truth.

# %%
import matplotlib.pyplot as plt
import numpy as np

import proj

plt.style.use("proj.yuBasic")

# %%
rng = np.random.default_rng(42)
t = np.sort(rng.uniform(0, 100, 200))
y = rng.normal(size=t.size)

# %%
fig, ax = plt.subplots()
ax.plot(t, y, ".")
ax.set(xlabel="t", ylabel="y")
fig.savefig(proj.FIGS / "example.pdf")
