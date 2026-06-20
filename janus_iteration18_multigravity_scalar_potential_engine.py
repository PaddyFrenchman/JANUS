#!/usr/bin/env python3
"""
JANUS Iteration 18 beta1-only path-trigravity scalar-potential engine.

This engine extends the Iteration-17 diagonal minisuperspace potential Hessian
to Fourier-aligned scalar perturbations:
    A_i, psi_i, E_i

It uses a diagonal-vielbein scalar ansatz with wavevector aligned along x:
    n_i  = N_i (1 + A_i)
    s_ix = a_i exp(psi_i - k^2 E_i)
    s_iy = s_iz = a_i exp(psi_i)

It verifies H_AA = 0 exactly.

Scope boundary:
- shift variables B_i are not yet included;
- Einstein-Hilbert kinetic blocks are not yet included;
- therefore this is the exact interaction-potential scalar Hessian, not the
  final reduced K_red, G_red, or sound-speed matrix.
"""

from __future__ import annotations
import sympy as sp

Np, N0, Nm = sp.symbols("N_plus N_0 N_minus", real=True)
ap, a0, am = sp.symbols("a_plus a_0 a_minus", positive=True, real=True)
beta11, beta21 = sp.symbols("beta_11 beta_21", real=True)
k = sp.symbols("k", positive=True, real=True)

Ap, A0, Am = sp.symbols("A_plus A_0 A_minus", real=True)
psip, psi0, psim = sp.symbols("psi_plus psi_0 psi_minus", real=True)
Ep, E0, Em = sp.symbols("E_plus E_0 E_minus", real=True)

def tetrad(N, a, A, psi, E):
    return (
        N * (1 + A),
        a * sp.exp(psi - k**2 * E),
        a * sp.exp(psi),
        a * sp.exp(psi),
    )

def beta1_pair(left, right, beta):
    nl, xl, yl, zl = left
    nr, xr, yr, zr = right
    return beta * (
        nr * xl * yl * zl
        + nl * (xr * yl * zl + xl * yr * zl + xl * yl * zr)
    )

tp = tetrad(Np, ap, Ap, psip, Ep)
t0 = tetrad(N0, a0, A0, psi0, E0)
tm = tetrad(Nm, am, Am, psim, Em)

U = sp.expand(beta1_pair(tp, t0, beta11) + beta1_pair(t0, tm, beta21))
variables = [Ap, A0, Am, psip, psi0, psim, Ep, E0, Em]
zero = {variable: 0 for variable in variables}
H = sp.hessian(U, variables).subs(zero)

H_AA = H[:3, :3]
H_Aq = H[:3, 3:]
H_qq = H[3:, 3:]

if H_AA != sp.zeros(3, 3):
    raise RuntimeError("Lapse-linearity check failed.")

print("Verified H_AA = 0.")
print("\nH_Aq =")
sp.pprint(H_Aq)
print("\nH_qq =")
sp.pprint(H_qq)
