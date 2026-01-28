#!/usr/bin/env python3
"""Test that modified curves are smooth"""

from jv_curve_analyzer import JVCurveAnalyzer
import numpy as np
import matplotlib.pyplot as plt

# Test with real data
test_file = r"d:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt"

print("="*70)
print("Testing Curve Smoothness")
print("="*70)

# Load data
analyzer = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)

print("\nOriginal Parameters:")
print(f"  Voc: {analyzer.voc:.4f} V")
print(f"  Jsc: {analyzer.jsc:.4f} mA/cm^2")
print(f"  FF:  {analyzer.ff:.4f}")
print(f"  PCE: {analyzer.pce:.4f} %")

# Check original curve smoothness
original_current = analyzer.current_density.copy()
original_voltage = analyzer.voltage.copy()
original_derivative = np.diff(original_current) / np.diff(original_voltage)

print(f"\nOriginal curve derivative variance: {np.var(original_derivative):.6f}")

# Apply modifications
print("\nApplying modifications...")
print("  Voc: +5%")
print("  FF:  +10%")

analyzer.modify_voc(5.0)
analyzer.modify_ff(10.0)

print("\nModified Parameters:")
print(f"  Voc: {analyzer.voc:.4f} V")
print(f"  Jsc: {analyzer.jsc:.4f} mA/cm^2")
print(f"  FF:  {analyzer.ff:.4f}")
print(f"  PCE: {analyzer.pce:.4f} %")

# Check modified curve smoothness
modified_current = analyzer.current_density
modified_voltage = analyzer.voltage
modified_derivative = np.diff(modified_current) / np.diff(modified_voltage)

print(f"\nModified curve derivative variance: {np.var(modified_derivative):.6f}")

# Calculate smoothness metric (lower is smoother)
smoothness_ratio = np.var(modified_derivative) / np.var(original_derivative)
print(f"Smoothness ratio (modified/original): {smoothness_ratio:.2f}")

if smoothness_ratio < 2.0:
    print("\n[PASS] Modified curve is smooth (similar to original)")
else:
    print("\n[WARNING] Modified curve may be less smooth than original")

# Check for any anomalies
# Note: Negative current is NORMAL for solar cells (power-generating region)
max_discontinuity = np.max(np.abs(np.diff(modified_current)))
has_large_jumps = max_discontinuity > 2.0 * np.abs(analyzer.jsc)

print(f"\nPhysical checks:")
print(f"  Current range: {modified_current.min():.2f} to {modified_current.max():.2f} mA/cm^2")
print(f"  Max discontinuity: {max_discontinuity:.4f} mA/cm^2")
print(f"  Large jumps (>2x Jsc): {'YES [ERROR]' if has_large_jumps else 'NO [OK]'}")

# Create comparison plot
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Plot curves
ax1.plot(original_voltage, original_current, 'o-', label='Original', alpha=0.7)
ax1.plot(modified_voltage, modified_current, 's-', label='Modified', alpha=0.7)
ax1.set_xlabel('Voltage (V)')
ax1.set_ylabel('Current Density (mA/cm^2)')
ax1.set_title('J-V Curves Comparison')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Plot derivatives (smoothness indicator)
ax2.plot(original_voltage[:-1], original_derivative, 'o-', label='Original dJ/dV', alpha=0.7)
ax2.plot(modified_voltage[:-1], modified_derivative, 's-', label='Modified dJ/dV', alpha=0.7)
ax2.set_xlabel('Voltage (V)')
ax2.set_ylabel('dJ/dV (Derivative)')
ax2.set_title('Curve Smoothness (Derivative)')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(r'd:\Desktop\cloud code starter\smoothness_test.png', dpi=150)
print(f"\nSmoothing comparison plot saved to: smoothness_test.png")

print("\n" + "="*70)
print("Test Complete!")
print("="*70)
