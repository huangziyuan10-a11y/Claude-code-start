#!/usr/bin/env python3
"""
Quick demo script showing how to use the analyzer in code
This is useful if you want to automate your analysis
"""

from jv_curve_analyzer import JVCurveAnalyzer

# Your data file
data_file = r"d:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt"

print("="*70)
print("DEMO: Analyzing Solar Cell J-V Curve")
print("="*70)

# Step 1: Load and analyze
print("\nStep 1: Loading data...")
analyzer = JVCurveAnalyzer(
    filepath=data_file,
    subcell_number=4,      # 4 cells in series
    subcell_area=0.09      # 0.09 cm² per cell
)

print("\nStep 2: Original parameters")
analyzer.display_parameters()

# Step 2: Modify the curve
print("\nStep 3: Applying modifications...")
print("  - Increasing Voc by 5%")
print("  - Increasing FF by 10%")
analyzer.modify_voc(5.0)
analyzer.modify_ff(10.0)

print("\nStep 4: Modified parameters")
analyzer.display_parameters()

# Step 3: Export
print("\nStep 5: Exporting modified data...")
output_file = r"d:\Desktop\cloud code starter\demo_output.txt"
analyzer.export_data(output_file)

print("\n" + "="*70)
print("DEMO COMPLETE!")
print("="*70)
print("\nWhat you can do now:")
print("  1. Check the exported file:", output_file)
print("  2. Run: python jv_curve_analyzer.py  (for interactive mode)")
print("  3. Read: TUTORIAL.md  (for step-by-step guide)")
print("="*70)
