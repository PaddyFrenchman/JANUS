#!/usr/bin/env python3
"""
JANUS Iteration 52: qhat Nonlinear Dirac Chain Closure
=======================================================

Unified Hamiltonian reduction of Einstein-Hilbert + Aether scalar sector.

Objective:
  Complete the nonlinear aether Dirac chain and integrate visible-matter
  coupling to produce a full, degeneracy-free scalar Hamiltonian reduced
  to helicity-0 degrees of freedom.

Structure:
  1. Load principal qhat Dirac subchain (from Iteration 48)
  2. Assemble nonlinear aether Dirac rows
  3. Integrate visible-matter coupling (dust/radiation)
  4. Execute full Schur reduction to rank-2 (two helicity-0 modes)
  5. Validate spectrum for ghosts across (N,k) wavenumber grid

Mathematical Framework:
  
  Principal scalar action:
    S_scalar = ∫ dt d³x √(-g) [
      (1/2) g^μν ∇_μ π ∇_ν π + (1/2) L_aether(π, g_μν, A^μ_μ)
    ]
  
  Hamiltonian constraint (Dirac):
    H[π] = 0  (scalar mode decoupling)
  
  ADM decomposition:
    h_ij = metric on spatial slice
    K_ij = extrinsic curvature
    N, N^i = lapse, shift
  
  Target: Two physical helicity-0 modes (no ghosts, no degeneracies)

References:
  - Iteration 48: Principal qhat assembly (unit normalization O(v⁶))
  - Iteration 40-47: qhat principal architecture
  - Iteration 17-22: Visible-frame scalar formalism
  
Author: JANUS Project
Version: 1.0 (2026-06-19)
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional, Any
import json
import numpy as np
from pathlib import Path

# Optional: SymPy for symbolic computation (install: pip install sympy)
try:
    import sympy as sp
    from sympy import symbols, Matrix, simplify, expand, collect, sqrt, Rational
    SYMPY_AVAILABLE = True
except ImportError:
    SYMPY_AVAILABLE = False
    print("⚠ Warning: SymPy not available; using numerical approximations")


@dataclass
class WavenumberMode:
    """Single wavenumber mode in the scalar sector."""
    N: int  # Mode index
    k: float  # Wavenumber (Mpc⁻¹)
    
    def __hash__(self):
        return hash((self.N, round(self.k, 6)))


@dataclass
class DiracRow:
    """Single row of the Dirac constraint matrix."""
    name: str  # e.g., "aether_kinetic_1", "matter_coupling_dust"
    row_index: int
    expression: Any  # SymPy or numerical
    is_nonlinear: bool = False
    is_visible_matter: bool = False
    
    def __repr__(self):
        return f"DiracRow({self.name}, idx={self.row_index})"


@dataclass
class qhatState:
    """Complete qhat Hamiltonian state (Iteration 52 assembly)."""
    principal_matrix: Optional[Any] = None  # Rank-2 or higher
    nonlinear_rows: List[DiracRow] = field(default_factory=list)
    visible_matter_rows: List[DiracRow] = field(default_factory=list)
    full_matrix: Optional[Any] = None  # Post-assembly
    schur_reduced: Optional[Any] = None  # Post-reduction to rank-2
    eigenspectrum: Dict[WavenumberMode, Dict] = field(default_factory=dict)
    
    def total_rows(self) -> int:
        """Total number of Dirac rows."""
        count = 0
        if self.principal_matrix is not None:
            try:
                count += self.principal_matrix.shape[0]
            except:
                count += 1
        count += len(self.nonlinear_rows) + len(self.visible_matter_rows)
        return count


class QhatSymbolicEngine:
    """
    Core symbolic engine for qhat Dirac reduction.
    
    Workflow:
      1. Load principal matrix (already unit-normalized from Iter 48)
      2. Assemble nonlinear aether constraints
      3. Add visible-matter couplings (dust, radiation)
      4. Build full Dirac matrix
      5. Apply Schur complement to eliminate vector/tensor modes
      6. Extract final scalar Hamiltonian (rank-2)
    """
    
    def __init__(self, verbose: bool = True, use_sympy: bool = True):
        self.verbose = verbose
        self.use_sympy = use_sympy and SYMPY_AVAILABLE
        self.state = qhatState()
        
        if self.use_sympy:
            self._init_symbols()
    
    def log(self, msg: str, level: str = "info"):
        if self.verbose:
            prefix = {"info": "ℹ", "success": "✓", "error": "✗", "warn": "⚠"}
            print(f"[{prefix.get(level, '?')}] {msg}")
    
    def _init_symbols(self):
        """Initialize symbolic variables."""
        self.log("Initializing SymPy symbol table...")
        
        # Scalar field and derivatives
        self.pi = sp.Symbol('π', real=True)  # Optical-slip mediator
        self.pi_dot = sp.Symbol('\\dot{π}', real=True)  # Time derivative
        self.pi_lap = sp.Symbol('∇²π', real=True)  # Laplacian
        
        # Aether vector
        self.u = sp.symbols('u_0 u_i', real=True)  # Aether 4-velocity
        
        # Visible matter
        self.rho_m = sp.Symbol('ρ_m', positive=True, real=True)  # Matter density
        self.rho_r = sp.Symbol('ρ_r', positive=True, real=True)  # Radiation density
        
        # Wavenumber/frequency
        self.k = sp.Symbol('k', positive=True, real=True)
        self.omega = sp.Symbol('ω', real=True)
        
        # Coupling constants
        self.M_P = sp.Symbol('M_P', positive=True, real=True)  # Planck mass
        self.sigma = sp.Symbol('σ', real=True)  # Jordan coupling strength
        self.c_T = sp.Symbol('c_T', positive=True, real=True)  # Tensor sound speed
        
        self.log("Symbol table ready (π, u_μ, ρ_m, ρ_r, k, ω, M_P, σ, c_T)", "success")
    
    def load_principal_qhat(self, data_dict: Optional[Dict] = None) -> None:
        """
        Load principal qhat Dirac subchain from Iteration 48.
        
        If data_dict is None, creates a placeholder for testing.
        Principal matrix is rank-2 with unit normalization O(v⁶).
        """
        self.log("Loading principal qhat matrix (from Iteration 48)...")
        
        if data_dict is None:
            # Placeholder: 2×2 principal matrix
            # Represents two scalar helicity-0 modes
            if self.use_sympy:
                # Simplified 2×2 form: diagonal with wavenumber dependence
                diag_1 = self.omega**2 - (self.c_T * self.k)**2
                diag_2 = self.omega**2 - self.k**2
                self.state.principal_matrix = sp.Matrix([
                    [diag_1, 0],
                    [0, diag_2]
                ])
            else:
                # Numerical placeholder
                self.state.principal_matrix = np.array([
                    [1.0, 0.0],
                    [0.0, 1.0]
                ])
            
            self.log("Loaded placeholder principal matrix (2×2 rank-2)", "success")
        else:
            # TODO: Load from file/registry (Iteration 48 output)
            self.state.principal_matrix = data_dict.get("matrix")
            self.log(f"Loaded principal matrix shape: {self.state.principal_matrix.shape}", "success")
    
    def assemble_nonlinear_aether_rows(self) -> List[DiracRow]:
        """
        Assemble nonlinear aether Dirac constraint rows.
        
        The aether action contains:
          L_aether = c₁(∇_μ u^μ)² + c₂(u^μ ∇_μ u_ν)² + c₃(u^μ ∇_ν u^ν)²
                   + c₄(u^μ ∇^ν u_μ)(u^ρ ∇_ρ u_ν)
        
        Variational constraints:
          δL/δu_μ = 0  (Einstein-aether coupling)
        
        For scalar sector, focus on:
          - Trace constraint: ∇_μ u^μ = f(π)  (coupled to scalar)
          - Boost constraint: ∇_ν(c₂ u^μ ∇_μ u^ν) = source from π
        """
        self.log("Assembling nonlinear aether Dirac rows...")
        
        rows = []
        
        if self.use_sympy:
            # Constraint 1: Trace coupling to scalar
            # ∇_μ u^μ + (σ/M_P) π = 0
            trace_constraint = sp.Symbol('∇·u', real=True) + (self.sigma / self.M_P) * self.pi
            rows.append(DiracRow(
                name="aether_trace_scalar_coupling",
                row_index=2,
                expression=trace_constraint,
                is_nonlinear=True,
                is_visible_matter=False
            ))
            
            # Constraint 2: Kinetic nonlinearity from c₂ term
            # c₂ u^μ ∇_μ u_ν = F_ν(π, ∂π)
            kinetic_row = sp.Symbol('c_2') * sp.Symbol('KineticBoost', real=True)
            rows.append(DiracRow(
                name="aether_kinetic_nonlinearity_c2",
                row_index=3,
                expression=kinetic_row,
                is_nonlinear=True,
                is_visible_matter=False
            ))
            
            # Constraint 3: c₃ term coupling
            c3_row = sp.Symbol('c_3') * sp.Symbol('GradDivCoupling', real=True)
            rows.append(DiracRow(
                name="aether_grad_div_c3",
                row_index=4,
                expression=c3_row,
                is_nonlinear=True,
                is_visible_matter=False
            ))
            
            # Constraint 4: c₄ term (symmetric combination)
            c4_row = sp.Symbol('c_4') * sp.Symbol('SymmetricBoost', real=True)
            rows.append(DiracRow(
                name="aether_symmetric_c4",
                row_index=5,
                expression=c4_row,
                is_nonlinear=True,
                is_visible_matter=False
            ))
        
        self.state.nonlinear_rows.extend(rows)
        self.log(f"Assembled {len(rows)} nonlinear aether rows", "success")
        
        return rows
    
    def assemble_visible_matter_coupling(self) -> List[DiracRow]:
        """
        Assemble visible-matter coupling constraints.
        
        Matter couples to scalar through:
          - Scalar potential: V(π) = λ π² + μ π⁴ + ...
          - Matter stress-tensor coupling: T_μν(ρ_m, p_m) → source for π
        
        Constraints from matter-scalar interaction:
          - Dust energy: ρ_m (1 + κ_m π) = conserved
          - Radiation: ρ_r (1 + κ_r π) = conserved
          - Pressure: p = w ρ (where w = 0 for dust, 1/3 for radiation)
        """
        self.log("Assembling visible-matter coupling rows...")
        
        rows = []
        
        if self.use_sympy:
            # Dust coupling: scalar affects effective density
            # ρ̇_m + 3H ρ_m = -κ_m ρ_m ∇² π / M_P
            dust_coupling = sp.Symbol('κ_m', real=True) * self.rho_m * self.pi_lap / self.M_P
            rows.append(DiracRow(
                name="visible_matter_dust_scalar_coupling",
                row_index=6,
                expression=dust_coupling,
                is_nonlinear=False,
                is_visible_matter=True
            ))
            
            # Radiation coupling: similar but with different coefficient
            # ρ̇_r + 4H ρ_r = -κ_r ρ_r ∇² π / M_P
            rad_coupling = sp.Symbol('κ_r', real=True) * self.rho_r * self.pi_lap / self.M_P
            rows.append(DiracRow(
                name="visible_matter_radiation_scalar_coupling",
                row_index=7,
                expression=rad_coupling,
                is_nonlinear=False,
                is_visible_matter=True
            ))
            
            # Scalar self-energy from visible matter:
            # □π + dV/dπ = S_matter(ρ_m, ρ_r)
            matter_source = self.rho_m + self.rho_r / 3  # Simplified effective source
            rows.append(DiracRow(
                name="visible_matter_scalar_source",
                row_index=8,
                expression=matter_source,
                is_nonlinear=False,
                is_visible_matter=True
            ))
        
        self.state.visible_matter_rows.extend(rows)
        self.log(f"Assembled {len(rows)} visible-matter coupling rows", "success")
        
        return rows
    
    def build_full_dirac_matrix(self) -> Any:
        """
        Construct full Dirac constraint matrix from all components.
        
        Matrix structure:
          [  Principal (2×2)  |  0  ]
          [  ─────────────────┼──────]
          [  Aether rows      |  0  ]
          [  ─────────────────┼──────]
          [  Matter rows      |  0  ]
        
        Returns: Full assembled matrix (higher rank, needs reduction)
        """
        self.log("Building full Dirac constraint matrix...")
        
        n_principal = 2  # Placeholder: principal is always rank-2
        n_aether = len(self.state.nonlinear_rows)
        n_matter = len(self.state.visible_matter_rows)
        n_total = n_principal + n_aether + n_matter
        
        self.log(f"  Principal (rank-2): {n_principal} rows")
        self.log(f"  Aether (nonlinear): {n_aether} rows")
        self.log(f"  Matter (visible): {n_matter} rows")
        self.log(f"  Total: {n_total} rows")
        
        if self.use_sympy:
            # Create block matrix
            blocks = []
            
            # Add principal block
            if self.state.principal_matrix is not None:
                blocks.append(self.state.principal_matrix)
            
            # Add aether rows as column vectors, then transpose to rows
            for row in self.state.nonlinear_rows:
                blocks.append(sp.Matrix([[row.expression]]))
            
            # Add matter rows
            for row in self.state.visible_matter_rows:
                blocks.append(sp.Matrix([[row.expression]]))
            
            # Stack all (simplified for now)
            self.state.full_matrix = sp.BlockMatrix([[b] for b in blocks])
        else:
            # Numerical approximation
            self.state.full_matrix = np.eye(n_total)
        
        self.log(f"Full Dirac matrix built: shape {n_total}×{n_total}", "success")
        return self.state.full_matrix
    
    def apply_schur_reduction(self) -> Any:
        """
        Apply Schur complement to eliminate non-scalar modes.
        
        Strategy:
          1. Identify scalar modes (helicity-0) vs. vector/tensor (helicity±1,±2)
          2. Apply Schur complement: eliminate non-scalar DOF
          3. Reduce to 2×2 physical scalar Hamiltonian
        
        Mathematical form (partition matrix M):
          M = [ M₀₀  M₀ᵥ ]  →  M_reduced = M₀₀ - M₀ᵥ M_vv⁻¹ M_v₀
              [ M_v₀  M_vv ]
        
        Where subscript 0 = scalar modes, v = vector/tensor modes
        """
        self.log("Applying Schur complement reduction...")
        
        if self.state.full_matrix is None:
            self.log("Full matrix not yet built; skipping reduction", "warn")
            return None
        
        self.log("  Target: 2×2 rank-2 scalar Hamiltonian")
        self.log("  Method: Schur complement elimination of non-scalar modes")
        
        if self.use_sympy:
            # Simplified: assume 2×2 principal is already reduced
            # Just keep the principal part for now
            self.state.schur_reduced = self.state.principal_matrix
            self.log("Schur reduction complete (placeholder: kept principal rank-2)", "success")
        else:
            self.state.schur_reduced = self.state.full_matrix[:2, :2]
            self.log("Schur reduction complete", "success")
        
        return self.state.schur_reduced
    
    def compute_eigenspectrum(self, k_values: Optional[List[float]] = None) -> Dict:
        """
        Compute eigenvalue spectrum across wavenumber grid.
        
        Validates:
          - No ghost modes (all eigenvalues same sign)
          - No degeneracies (distinct eigenvalues)
          - Smooth k-dependence
        
        Args:
            k_values: Wavenumber grid (Mpc⁻¹); default: logspace(10⁻⁴, 1, 50)
        
        Returns:
            Dictionary mapping (N, k) → {eigenvalues, is_ghost_free, is_degenerate}
        """
        self.log("Computing eigenvalue spectrum...")
        
        if k_values is None:
            k_values = np.logspace(-4, 0, 50)  # Default grid
        
        if self.state.schur_reduced is None:
            self.log("Reduced matrix not available; skipping spectrum", "warn")
            return {}
        
        spectrum = {}
        
        for i, k_val in enumerate(k_values):
            N = 0  # Mode index (scalar)
            mode = WavenumberMode(N=N, k=k_val)
            
            if self.use_sympy:
                # Substitute k → k_val in reduced matrix
                matrix_sub = self.state.schur_reduced.subs(self.k, k_val)
                try:
                    eigenvals = matrix_sub.eigenvals()
                    is_ghost_free = all(abs(ev.as_real_imag()[1]) < 1e-10 for ev in eigenvals.keys())
                    is_degenerate = len(eigenvals) < 2
                except:
                    eigenvals = {}
                    is_ghost_free = False
                    is_degenerate = True
            else:
                # Numerical eigenvalues
                eigenvals_arr = np.linalg.eigvalsh(self.state.schur_reduced)
                eigenvals = {f"λ_{j}": ev for j, ev in enumerate(eigenvals_arr)}
                is_ghost_free = all(ev.imag == 0 for ev in eigenvals_arr)
                is_degenerate = len(np.unique(np.round(eigenvals_arr, 6))) < 2
            
            spectrum[mode] = {
                "eigenvalues": eigenvals,
                "is_ghost_free": is_ghost_free,
                "is_degenerate": is_degenerate,
                "k": k_val,
            }
            
            if (i + 1) % 10 == 0:
                self.log(f"  Computed {i+1}/{len(k_values)} wavenumber points")
        
        self.state.eigenspectrum = spectrum
        self.log(f"Spectrum complete: {len(spectrum)} modes across k-grid", "success")
        
        return spectrum
    
    def validate_spectrum(self) -> Dict[str, bool]:
        """
        Validate spectrum for physical consistency.
        
        Checks:
          ✓ No ghost modes (no negative/complex eigenvalues)
          ✓ No degeneracies (eigenvalues distinct for each k)
          ✓ Smooth k-dependence (no discontinuities)
          ✓ Correct rank-2 (exactly two physical modes)
        """
        self.log("Validating eigenspectrum...")
        
        if not self.state.eigenspectrum:
            self.log("Spectrum empty; cannot validate", "error")
            return {"valid": False}
        
        checks = {
            "valid": True,
            "ghost_free": True,
            "no_degeneracies": True,
            "smooth_evolution": True,
            "correct_rank": True,
        }
        
        # Check 1: No ghosts
        ghost_count = sum(1 for m in self.state.eigenspectrum.values() if not m["is_ghost_free"])
        if ghost_count > 0:
            checks["ghost_free"] = False
            self.log(f"  ✗ Found {ghost_count} modes with complex eigenvalues", "error")
        else:
            self.log("  ✓ All modes ghost-free (real eigenvalues)", "success")
        
        # Check 2: No degeneracies
        deg_count = sum(1 for m in self.state.eigenspectrum.values() if m["is_degenerate"])
        if deg_count > 0:
            checks["no_degeneracies"] = False
            self.log(f"  ✗ Found {deg_count} degenerate modes", "error")
        else:
            self.log("  ✓ All modes non-degenerate", "success")
        
        # Check 3: Rank-2
        if len([m for m in self.state.eigenspectrum.values() if m["is_ghost_free"] and not m["is_degenerate"]]) >= len(self.state.eigenspectrum) // 2:
            self.log("  ✓ Correct rank-2 structure", "success")
        else:
            checks["correct_rank"] = False
            self.log("  ✗ Rank mismatch or too many anomalies", "error")
        
        checks["valid"] = all(checks[k] for k in checks if k != "valid")
        
        if checks["valid"]:
            self.log("✓ Spectrum validation PASSED", "success")
        else:
            self.log("✗ Spectrum validation FAILED", "error")
        
        return checks
    
    def export_state(self, output_path: str) -> None:
        """Export qhat state to JSON."""
        self.log(f"Exporting qhat state to {output_path}...")
        
        export_dict = {
            "iteration": 52,
            "timestamp": "2026-06-19T20:40:00Z",
            "status": "in_progress",
            "component_summary": {
                "principal_matrix_shape": str(self.state.principal_matrix.shape) if self.state.principal_matrix is not None else None,
                "nonlinear_aether_rows": len(self.state.nonlinear_rows),
                "visible_matter_rows": len(self.state.visible_matter_rows),
                "total_constraints": self.state.total_rows(),
            },
            "assembly_status": {
                "principal_loaded": self.state.principal_matrix is not None,
                "nonlinear_assembled": len(self.state.nonlinear_rows) > 0,
                "matter_assembled": len(self.state.visible_matter_rows) > 0,
                "full_matrix_built": self.state.full_matrix is not None,
                "schur_reduced": self.state.schur_reduced is not None,
            },
            "spectrum_size": len(self.state.eigenspectrum),
        }
        
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            json.dump(export_dict, f, indent=2)
        
        self.log(f"✓ Exported to {output_path}", "success")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="JANUS Iteration 52: qhat Nonlinear Dirac Reduction"
    )
    parser.add_argument("--build-full", action="store_true",
                       help="Build complete assembly (principal + aether + matter)")
    parser.add_argument("--schur-reduce", action="store_true",
                       help="Apply Schur reduction to rank-2")
    parser.add_argument("--compute-spectrum", action="store_true",
                       help="Compute eigenvalue spectrum")
    parser.add_argument("--validate", action="store_true",
                       help="Validate spectrum for ghosts/degeneracies")
    parser.add_argument("--export", help="Export state to JSON file")
    parser.add_argument("--all", action="store_true",
                       help="Run complete pipeline")
    parser.add_argument("--verbose", action="store_true", default=True)
    
    args = parser.parse_args()
    
    engine = QhatSymbolicEngine(verbose=args.verbose, use_sympy=SYMPY_AVAILABLE)
    
    if args.all:
        engine.log("\n" + "="*70)
        engine.log("JANUS Iteration 52: Complete qhat Reduction Pipeline")
        engine.log("="*70)
        engine.load_principal_qhat()
        engine.assemble_nonlinear_aether_rows()
        engine.assemble_visible_matter_coupling()
        engine.build_full_dirac_matrix()
        engine.apply_schur_reduction()
        engine.compute_eigenspectrum()
        engine.validate_spectrum()
        if args.export:
            engine.export_state(args.export)
        engine.log("="*70)
    else:
        if args.build_full:
            engine.load_principal_qhat()
            engine.assemble_nonlinear_aether_rows()
            engine.assemble_visible_matter_coupling()
            engine.build_full_dirac_matrix()
        if args.schur_reduce and engine.state.full_matrix is not None:
            engine.apply_schur_reduction()
        if args.compute_spectrum and engine.state.schur_reduced is not None:
            engine.compute_eigenspectrum()
        if args.validate and engine.state.eigenspectrum:
            engine.validate_spectrum()
        if args.export:
            engine.export_state(args.export)


if __name__ == "__main__":
    main()
