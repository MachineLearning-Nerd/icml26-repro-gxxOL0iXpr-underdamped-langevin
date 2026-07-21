"""Clean-room Underdamped Langevin Monte Carlo (ULMC) and overdamped LMC, from
"Dimension-Independent Convergence of Underdamped Langevin Monte Carlo" (arXiv 2603.02429). numpy, CPU.

ULD: dx = v dt; dv = -gamma v dt - grad V(x) dt + sqrt(2 gamma) dB.  ULMC = Euler-Maruyama.
For Gaussian target V(x)=0.5 x^T A x, pi = N(0, A^{-1}); KL(samples, pi) is exact (parametric).
Dimension-free KL bound depends on tr(H) (H upper-bounds Hess V = A), not d.
"""
from __future__ import annotations
import numpy as np


def ulmc(A, N, steps, dt, gamma=1.0, seed=0):
    """Underdamped LMC: N particles, target N(0, A^{-1}). Returns final positions (N, d)."""
    rng = np.random.default_rng(seed); d = A.shape[0]
    x = rng.standard_normal((N, d)) * 2.0; v = rng.standard_normal((N, d))
    sqrt2gdt = np.sqrt(2 * gamma * dt)
    for _ in range(steps):
        grad = x @ A.T                              # grad V = A x
        v = v - gamma * v * dt - grad * dt + sqrt2gdt * rng.standard_normal((N, d))
        x = x + v * dt
    return x


def lmc_overdamped(A, N, steps, dt, seed=0):
    """Overdamped Langevin Monte Carlo: x -= grad V dt + sqrt(2 dt) xi."""
    rng = np.random.default_rng(seed); d = A.shape[0]
    x = rng.standard_normal((N, d)) * 2.0
    s2dt = np.sqrt(2 * dt)
    for _ in range(steps):
        x = x - (x @ A.T) * dt + s2dt * rng.standard_normal((N, d))
    return x


def kl_gaussian(samples, A):
    """KL( N(mu_s, Sigma_s) || N(0, A^{-1}) ) for target N(0, A^{-1}). Parametric, exact."""
    d = A.shape[0]
    mu = samples.mean(0)
    Sigma = np.cov(samples.T) + 1e-8 * np.eye(d)
    Ainv = np.linalg.inv(A)
    kl = 0.5 * (np.trace(Ainv @ Sigma) + mu @ Ainv @ mu - d + np.log(np.linalg.det(A) / max(np.linalg.det(Sigma), 1e-300)))
    return float(max(kl, 0.0))


def make_potential(d, trH, seed=0):
    """Diagonal A with trace = trH (H upper-bounds Hess V = A). Eigenvalues spread, tr fixed."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(0.5, 2.0, d)
    w = w / w.sum() * trH                            # normalize so trace(A) = trH
    return np.diag(w)
