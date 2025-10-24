import numpy as np
import matplotlib.pyplot as plt
import os

class IDMR_GRB_Simulator:
    def __init__(self):
        # AJUSTES FINALES PARA MASA REALISTA
        self.alpha = 8.45e-11    # Aumentado 9 órdenes más (para ~GeV)
        self.beta = 1.00e-15     # Aumentado 10 órdenes más
        self.epsilon = 1.00e-10  # Mantenido razonable
        self.phi_0 = 246e3       # Mantenido
        self.w = 1e3             # Mantenido (1000 km)

    def scalar_field_profile(self, r):
        # r ya está en km, no necesita conversión
        return self.phi_0 * np.exp(-(r / self.w)**2)

    def scalar_field_derivative(self, r):
        phi = self.scalar_field_profile(r)
        return -2 * r / self.w**2 * phi

    def dual_mass_mechanism(self, r):
        phi = self.scalar_field_profile(r)
        dphi_dr = self.scalar_field_derivative(r)
        conventional_term = self.alpha * phi**2
        kinetic_term = self.beta * (dphi_dr**2)
        return conventional_term, kinetic_term, conventional_term + kinetic_term

    def metric_modulation(self, r):
        phi = self.scalar_field_profile(r)
        return 1 + self.epsilon * phi**2

    def geometric_scalar_connection(self, r):
        phi = self.scalar_field_profile(r)
        dphi_dr = self.scalar_field_derivative(r)
        denominator = 1 + self.epsilon * phi**2
        denominator = np.where(denominator == 0, 1e-30, denominator)
        return (self.epsilon * phi * dphi_dr) / denominator

    def generate_plots(self, r_max=5e6, points=1000):
        r = np.linspace(0.1, r_max, points)  # Empezar desde 0.1 km
        
        phi = self.scalar_field_profile(r)
        g_00 = self.metric_modulation(r)
        Gamma_r = self.geometric_scalar_connection(r)
        mass_conv, mass_kin, mass_total = self.dual_mass_mechanism(r)

        output_dir = "idmr_ym_grb_simulation"
        os.makedirs(output_dir, exist_ok=True)

        plt.rcParams.update({
            'font.family': 'DejaVu Sans',
            'font.size': 10,
            'axes.labelsize': 11,
            'axes.titlesize': 12,
            'legend.fontsize': 9
        })

        # GRÁFICO PRINCIPAL
        fig, axes = plt.subplots(2, 3, figsize=(16, 10))
        fig.suptitle('IDMR-YM Framework: Scalar-Tensor System for GRB', fontsize=14, fontweight='bold')

        # Campo escalar
        axes[0,0].plot(r/1e6, phi/1e3, color='blue', linestyle='-', linewidth=2)
        axes[0,0].set_xlabel('Radial Distance (×10⁶ km)')
        axes[0,0].set_ylabel('Scalar Field ϕ (×10³ GeV)')
        axes[0,0].set_title('Scalar Field Profile')
        axes[0,0].grid(True, alpha=0.3)

        # Modulación métrica
        axes[0,1].plot(r/1e6, g_00, color='red', linestyle='-', linewidth=2)
        axes[0,1].axhline(y=1, color='black', linestyle='--', alpha=0.7, label='Flat spacetime')
        axes[0,1].set_xlabel('Radial Distance (×10⁶ km)')
        axes[0,1].set_ylabel('Metric Component g₀₀')
        axes[0,1].set_title('Metric Modulation')
        axes[0,1].grid(True, alpha=0.3)
        axes[0,1].legend(fontsize=8)

        # Masa dual
        axes[0,2].plot(r/1e6, mass_conv, color='green', linestyle='-', linewidth=1.5, label='Conventional')
        axes[0,2].plot(r/1e6, mass_kin, color='orange', linestyle='-', linewidth=1.5, label='Kinetic')
        axes[0,2].plot(r/1e6, mass_total, color='purple', linestyle='-', linewidth=2, label='Total')
        axes[0,2].set_xlabel('Radial Distance (×10⁶ km)')
        axes[0,2].set_ylabel('Mass (GeV)')
        axes[0,2].set_title('Dual Mass Mechanism')
        axes[0,2].grid(True, alpha=0.3)
        axes[0,2].legend(fontsize=8)

        # Conexión escalar
        axes[1,0].plot(r/1e6, Gamma_r, color='brown', linestyle='-', linewidth=2)
        axes[1,0].set_xlabel('Radial Distance (×10⁶ km)')
        axes[1,0].set_ylabel('Scalar Connection Γ_r (km⁻¹)')
        axes[1,0].set_title('Geometric Scalar Connection')
        axes[1,0].grid(True, alpha=0.3)

        # Desviación métrica
        axes[1,1].plot(r/1e6, g_00 - 1, color='purple', linestyle='-', linewidth=2)
        axes[1,1].set_xlabel('Radial Distance (×10⁶ km)')
        axes[1,1].set_ylabel('Metric Deviation δg₀₀')
        axes[1,1].set_title('Metric Deviation from Flat Spacetime')
        axes[1,1].grid(True, alpha=0.3)

        # Gradiente del campo escalar
        dphi_dr = self.scalar_field_derivative(r)
        axes[1,2].plot(r/1e6, dphi_dr, color='teal', linestyle='-', linewidth=2)
        axes[1,2].set_xlabel('Radial Distance (×10⁶ km)')
        axes[1,2].set_ylabel('Scalar Gradient (GeV/km)')
        axes[1,2].set_title('Scalar Field Gradient')
        axes[1,2].grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig(f"{output_dir}/idmr_ym_complete_system.png", dpi=300, bbox_inches='tight')
        plt.close()

        # GRÁFICO ADICIONAL: Comparación normalizada
        plt.figure(figsize=(12, 8))
        
        def safe_normalize(data):
            max_val = np.max(np.abs(data))
            return data / max_val if max_val > 0 else data
        
        phi_norm = safe_normalize(phi)
        g00_dev_norm = safe_normalize(g_00 - 1)
        mass_norm = safe_normalize(mass_total)
        Gamma_norm = safe_normalize(Gamma_r)
        
        # CORREGIDO: Separar color y estilo de línea
        plt.plot(r/1e6, phi_norm, color='blue', linestyle='-', linewidth=2, label='Scalar Field ϕ')
        plt.plot(r/1e6, g00_dev_norm, color='red', linestyle='--', linewidth=2, label='Metric Deviation δg₀₀')
        plt.plot(r/1e6, mass_norm, color='green', linestyle='-.', linewidth=2, label='Dual Mass m(ϕ)')
        plt.plot(r/1e6, Gamma_norm, color='orange', linestyle=':', linewidth=2, label='Scalar Connection Γ_r')  # CORREGIDO
        
        plt.xlabel('Radial Distance (×10⁶ km)', fontsize=12)
        plt.ylabel('Normalized Quantities', fontsize=12)
        plt.title('IDMR-YM: Normalized Radial Evolution', fontsize=14)
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f"{output_dir}/normalized_comparison.png", dpi=300, bbox_inches='tight')
        plt.close()

        self._print_comprehensive_summary(r, phi, mass_total, g_00, Gamma_r, output_dir)

        return {
            'radial_distance': r,
            'scalar_field': phi,
            'metric_component': g_00,
            'dual_mass': mass_total,
            'scalar_connection': Gamma_r
        }

    def _print_comprehensive_summary(self, r, phi, mass_total, g_00, Gamma_r, output_dir):
        print("\n" + "="*70)
        print("           IDMR-YM GRB SIMULATION: TECHNICAL SUMMARY")
        print("="*70)

        print(f"\nCALIBRATED PARAMETERS (IDMR-YM Framework):")
        print(f"  α = {self.alpha:.3e} GeV⁻¹")
        print(f"  β = {self.beta:.3e} GeV⁻³ km⁻²")
        print(f"  ε = {self.epsilon:.3e}")
        print(f"  ϕ₀ = {self.phi_0:.3e} GeV")
        print(f"  w = {self.w:.3e} km")

        print(f"\nCENTRAL VALUES (r = {r[0]:.1f} km):")
        print(f"  Scalar field: ϕ = {phi[0]:.3e} GeV")
        print(f"  Total mass: m(ϕ) = {mass_total[0]:.3e} GeV")
        print(f"  Metric component: g₀₀ = {g_00[0]:.10f}")
        print(f"  Metric deviation: δg₀₀ = {g_00[0] - 1:.3e}")
        print(f"  Scalar connection: Γ_r = {Gamma_r[0]:.3e} km⁻¹")

        mass_conv, mass_kin, _ = self.dual_mass_mechanism(r)
        kinetic_ratio_center = np.abs(mass_kin[0]) / (np.abs(mass_conv[0]) + 1e-50)

        print(f"\nMASS MECHANISM ANALYSIS:")
        print(f"  Conventional term (αϕ²): {mass_conv[0]:.3e} GeV")
        print(f"  Kinetic term (β(∂ϕ)²): {mass_kin[0]:.3e} GeV")
        print(f"  Kinetic/Conventional ratio: {kinetic_ratio_center:.3e}")

        # Encontrar radio donde el campo decae a 1/e
        idx_efold = np.where(phi < phi[0]/np.e)[0]
        if len(idx_efold) > 0:
            r_efold = r[idx_efold[0]]/1e3  # en miles de km
            print(f"  Characteristic radius (1/e field): {r_efold:.1f} ×10³ km")

        print(f"\nSIMULATION COMPLETED SUCCESSFULLY")
        print(f"Output directory: {output_dir}/")
        print(f"Files generated:")
        print(f"  - idmr_ym_complete_system.png")
        print(f"  - normalized_comparison.png")

def main():
    print("🚀 Initializing IDMR-YM GRB Simulation Framework...")
    simulator = IDMR_GRB_Simulator()
    print("📊 Generating scalar-tensor profiles and metric modulations...")
    results = simulator.generate_plots(r_max=2e6, points=1000)
    print("\n✅ Simulation completed! Files saved in 'idmr_ym_grb_simulation/' directory")

if __name__ == "__main__":
    main()
