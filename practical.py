"""Run python practical.py with NumPy and matplotlib."""
import numpy as np
import matplotlib.pyplot as plt

# The derivative 2x+3 vanishes at -1.5. Update both axes before measuring loss.
x = [5.]
for step in range(60):
    x.append(x[-1] - .1 * (2*x[-1] + 3))
x = np.array(x)
assert abs(x[-1]+1.5) < .001
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(x, x*x+3*x+4, '.-')
axes[0].set(xlabel='x', ylabel='Loss', title='Descent path')
for rate in [.001, .01, .5, 1., 1.5]:
    point = np.array([3., -4.])
    losses = [point @ point]
    for step in range(25):
        point -= rate * 2 * point
        losses.append(point @ point)
    # Compare the initial loss and every update against the closed form.
    np.testing.assert_allclose(losses, 25 * (1 - 2*rate)**(2*np.arange(26)))
    print(f"Rate {rate}: first step below 1% of initial loss",
          next((i for i, value in enumerate(losses) if value < .01*losses[0]), "not reached"))
    axes[1].plot(np.log1p(losses), label=str(rate))
axes[1].set(xlabel='Step', ylabel='log(1 + loss)', title='Two-variable descent')
axes[1].legend()
fig.tight_layout()
fig.savefig('descent.png')
print('Each coordinate scales by 1-2r. .001 shrinks slowly, .01 faster, .5 reaches zero immediately, 1.0 oscillates without improvement and 1.5 flips sign and doubles magnitude.')
