#!/usr/bin/env python3
"""
JANUS Iteration 12 numerical pipeline.

This is a benchmark and falsification scaffold, not a Boltzmann solver.
It evaluates:
- scale-dependent positive-photon lensing kernels;
- the range condition for negative convergence;
- toy negative-lens profiles;
- a diagnostic trigravity Higuchi continuation.

Run:
    python3 janus_iteration12_pipeline.py --output-dir ./janus_iteration12_output
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import argparse
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


@dataclass
class LensingKernelParams:
    beta_source: float = 0.8
    beta_photon: float = 0.8
    Z: float = 1.0
    mediator_range_mpc: float = 100.0

    @property
    def mass_mpc_inv(self) -> float:
        return 1.0 / self.mediator_range_mpc

    @property
    def amplitude(self) -> float:
        return 2.0 * self.beta_source * self.beta_photon / self.Z


def activation(k_mpc_inv, params: LensingKernelParams):
    k2 = np.asarray(k_mpc_inv) ** 2
    m2 = params.mass_mpc_inv ** 2
    return k2 / (k2 + m2)


def sigma_plus_plus(k_mpc_inv, params: LensingKernelParams):
    return 1.0 + params.amplitude * activation(k_mpc_inv, params)


def sigma_plus_minus(k_mpc_inv, params: LensingKernelParams):
    return 1.0 - params.amplitude * activation(k_mpc_inv, params)


def required_range_for_negative_lensing(structure_radius_mpc: float, beta_source: float, beta_photon: float, Z: float = 1.0):
    amp = 2.0 * beta_source * beta_photon / Z
    if amp <= 1.0:
        return math.inf
    return structure_radius_mpc / math.sqrt(amp - 1.0)


def negative_sphere_profile(kappa_center_abs: float = 0.12, n: int = 401):
    x = np.linspace(0.0, 1.5, n)
    kappa = np.where(x <= 1.0, -kappa_center_abs * np.sqrt(np.maximum(0.0, 1.0 - x*x)), 0.0)
    bar = np.zeros_like(x)
    for i, xx in enumerate(x):
        if xx == 0:
            bar[i] = kappa[0]
        else:
            bar[i] = 2.0 * np.trapezoid(kappa[:i+1] * x[:i+1], x[:i+1]) / xx**2
    gamma_t = bar - kappa
    mu = 1.0 / ((1.0 - kappa)**2 - gamma_t**2)
    delta_mag = -2.5 * np.log10(mu)
    return pd.DataFrame({"R_over_Rs": x, "kappa": kappa, "gamma_t": gamma_t, "mu": mu, "delta_magnitude": delta_mag})


def trigravity_continuation(z_values, omega_m=0.3, omega_lambda=0.7, m_over_H0=2.0):
    rows = []
    for z in z_values:
        E2 = omega_m * (1.0 + z)**3 + omega_lambda
        rows.append({
            "z": z,
            "H_over_H0": math.sqrt(E2),
            "K1_helicity0": 1.0 - 2.0 * E2 / m_over_H0**2,
            "K2_helicity0": 1.0 - 2.0 * E2 / (3.0 * m_over_H0**2),
        })
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="./janus_iteration12_output")
    args = parser.parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    k = np.logspace(-3, 1, 500)
    rows = []
    for rng in [1, 10, 60, 100, 200]:
        p = LensingKernelParams(mediator_range_mpc=rng)
        for kval in k:
            rows.append({"range_mpc": rng, "k_mpc_inv": kval, "Sigma_pp": float(sigma_plus_plus(kval, p)), "Sigma_pm": float(sigma_plus_minus(kval, p))})
    kernels = pd.DataFrame(rows)
    kernels.to_csv(out / "lensing_kernel_scan.csv", index=False)

    plt.figure(figsize=(8, 5))
    for rng in [1, 10, 60, 100, 200]:
        subset = kernels[kernels["range_mpc"] == rng]
        plt.semilogx(subset["k_mpc_inv"], subset["Sigma_pm"], label=f"{rng} Mpc")
    plt.axhline(0.0)
    plt.xlabel("k [Mpc$^{-1}$]")
    plt.ylabel(r"$\Sigma_{+-}(k)$")
    plt.title("Positive-photon response to hidden-sector overdensity")
    plt.legend(title="Mediator range")
    plt.tight_layout()
    plt.savefig(out / "cross_lensing_kernel.png", dpi=180)
    plt.close()

    sphere = negative_sphere_profile()
    sphere.to_csv(out / "negative_sphere_profile.csv", index=False)

    tri = trigravity_continuation(np.linspace(0, 3, 301))
    tri.to_csv(out / "trigravity_continuation.csv", index=False)

    print("Created JANUS Iteration 12 benchmark outputs in", out)


if __name__ == "__main__":
    main()
