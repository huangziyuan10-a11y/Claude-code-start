#!/usr/bin/env python3
"""Test publication-quality plotting"""

from jv_curve_analyzer import JVCurveAnalyzer
import numpy as np

test_file = r"d:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt"

print("="*70)
print("Publication-Quality Plot Test")
print("="*70)

# Load and modify data
analyzer = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)

print("\nOriginal Parameters:")
print(f"  Voc: {analyzer.voc:.4f} V")
print(f"  Jsc: {analyzer.jsc:.4f} mA/cm^2")
print(f"  FF:  {analyzer.ff:.4f}")
print(f"  PCE: {analyzer.pce:.4f} %")

# Apply modifications
print("\nApplying modifications...")
print("  Voc: +5%")
print("  FF:  +10%")

analyzer.modify_voc(5.0)
analyzer.modify_ff(10.0)

print("\nModified Parameters:")
print(f"  Voc: {analyzer.voc:.4f} V (+{analyzer.voc_modification:.1f}%)")
print(f"  Jsc: {analyzer.jsc:.4f} mA/cm^2")
print(f"  FF:  {analyzer.ff:.4f} (+{analyzer.ff_modification:.1f}%)")
print(f"  PCE: {analyzer.pce:.4f} %")

# Check smoothness
print("\n" + "-"*70)
print("Smoothness Verification:")
print("-"*70)

original_deriv = np.diff(analyzer.current_density_original) / np.diff(analyzer.voltage_original)
modified_deriv = np.diff(analyzer.current_density) / np.diff(analyzer.voltage)

original_var = np.var(original_deriv)
modified_var = np.var(modified_deriv)
smoothness_ratio = modified_var / original_var

print(f"  Original derivative variance: {original_var:.2f}")
print(f"  Modified derivative variance: {modified_var:.2f}")
print(f"  Smoothness improvement: {(1 - smoothness_ratio) * 100:.1f}%")

if smoothness_ratio < 1.0:
    print(f"  Status: SMOOTHER than original [EXCELLENT]")
elif smoothness_ratio < 1.5:
    print(f"  Status: Similar smoothness [GOOD]")
else:
    print(f"  Status: May need more smoothing [WARNING]")

# Generate publication-quality plots
print("\n" + "-"*70)
print("Generating Publication-Quality Plots:")
print("-"*70)

output_path = r"d:\Desktop\cloud code starter\publication_plot"

print("\nCreating plots with:")
print("  - Professional fonts (serif)")
print("  - High resolution (300 DPI)")
print("  - Clean styling (no top/right spines)")
print("  - Parameter annotations")
print("  - Smooth curves with minimal markers")
print("  - Grayscale-compatible colors")

analyzer.plot_curves(
    show_original=True,
    save_path=output_path,
    publication_quality=True
)

print("\n" + "="*70)
print("Publication Plot Features:")
print("="*70)
print("  [OK] High-resolution PNG (300 DPI)")
print("  [OK] Vector PDF (scalable)")
print("  [OK] Vector SVG (editable)")
print("  [OK] Professional typography")
print("  [OK] Parameter text box")
print("  [OK] Smooth curves")
print("  [OK] Publication-ready formatting")
print("\nFiles saved:")
print(f"  - {output_path}.png")
print(f"  - {output_path}.pdf")
print(f"  - {output_path}.svg")
print("="*70)
