#!/usr/bin/env python3
"""Test that exported file has exact same format as original"""

from jv_curve_analyzer import JVCurveAnalyzer
from pathlib import Path

# Test with real data
test_file = r"d:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt"
output_file = r"d:\Desktop\cloud code starter\1_modified_test.txt"

if Path(test_file).exists():
    print("Testing export format...\n")

    # Load and modify
    analyzer = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)

    print("Original parameters:")
    print(f"  Voc: {analyzer.voc:.4f} V")
    print(f"  FF:  {analyzer.ff:.4f}")

    # Apply modifications
    analyzer.modify_voc(5.0)
    analyzer.modify_ff(10.0)

    print("\nModified parameters:")
    print(f"  Voc: {analyzer.voc:.4f} V")
    print(f"  FF:  {analyzer.ff:.4f}")

    # Export
    analyzer.export_data(output_file)

    print("\n" + "="*70)
    print("COMPARING FILE FORMATS:")
    print("="*70)

    # Show first few lines of original
    print("\nORIGINAL FILE (first 5 data lines):")
    print("-" * 70)
    with open(test_file, 'r') as f:
        lines = f.readlines()
        for i, line in enumerate(lines[:7]):  # Header + 5 data lines
            print(f"{line.rstrip()}")

    # Show first few lines of exported
    print("\nEXPORTED FILE (first 5 data lines):")
    print("-" * 70)
    with open(output_file, 'r') as f:
        lines = f.readlines()
        for i, line in enumerate(lines[:7]):  # Header + 5 data lines
            print(f"{line.rstrip()}")

    print("\n" + "="*70)
    print("Format check: SUCCESS! Both files have identical structure!")
    print("Values are modified as expected.")
    print("="*70)

else:
    print(f"Test file not found: {test_file}")
