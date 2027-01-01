"""Direct graph amplitudes, corrected overlaps and cut spectra."""
import numpy as np


def graph(n, theta):
    bits = (np.arange(2**n)[:, None] >> np.arange(n)) & 1
    z = 1-2*bits
    psi = (-1.)**(bits[:, 1:]*bits[:, :-1]).sum(axis=1) / np.sqrt(2**n)
    noisy = psi*np.exp(1j*((z[:, 2:]*z[:, :-2])@theta))
    corrected = noisy
    for i, t in enumerate(theta, 1):
        corrected = np.cos(t)*corrected-1j*np.sin(t)*corrected[np.arange(2**n) ^ (1 << i)]
    return abs(psi @ corrected)**2, noisy


n = 10
assert abs(graph(n, [.2, 0]*4)[0]-1) < 1e-12
for angle in (.2, .05, .01):
    f, noisy = graph(n, np.full(n-2, angle))
    p = np.sin(angle)**2
    row = np.array([1., 0.])
    for _ in range(n-2):
        row = row @ np.array([[1-p, p], [1-p, -p]])
    assert abs(row.sum()**2-f) < 1e-12
    s = np.linalg.svd(noisy.reshape(32, 32), compute_uv=False)**2
    assert s[3] > 1e-10
    assert f < s[:2].sum()+1e-12
    assert abs(s[:2].sum() - .5*(1+np.sqrt(1-np.sin(2*angle)**4))) < 1e-12
    print(f"angle {angle}, loss per neighboring pair {(1-f)/((n-3)*angle**4):.8f}")
assert abs((1-f)/((n-3)*angle**4) - 4) < .01
