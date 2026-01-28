#!/usr/bin/env python3
"""Test that modified data has same number of points as original"""

from jv_curve_analyzer import JVCurveAnalyzer
from pathlib import Path

test_file = r"d:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt"

print("="*70)
print("Testing Point Count Constraint")
print("="*70)

# Load original data
analyzer = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)
original_points = len(analyzer.voltage)

print(f"\nOriginal data:")
print(f"  Points: {original_points}")
print(f"  Voltage range: {analyzer.voltage.min():.4f} to {analyzer.voltage.max():.4f} V")
print(f"  Current range: {analyzer.current_density.min():.2f} to {analyzer.current_density.max():.2f} mA/cm^2")

# Test 1: Voc modification
print("\n" + "-"*70)
print("Test 1: Voc Modification (+5%)")
print("-"*70)

analyzer.modify_voc(5.0)
voc_points = len(analyzer.voltage)

print(f"  After modification: {voc_points} points")
print(f"  Constraint check: {voc_points} == {original_points}? ", end="")

if voc_points == original_points:
    print("[PASS]")
else:
    print(f"[FAIL] - Point count changed!")

# Test 2: FF modification (on fresh data)
print("\n" + "-"*70)
print("Test 2: FF Modification (+10%)")
print("-"*70)

analyzer2 = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)
original_points2 = len(analyzer2.voltage)

analyzer2.modify_ff(10.0)
ff_points = len(analyzer2.voltage)

print(f"  After modification: {ff_points} points")
print(f"  Constraint check: {ff_points} == {original_points2}? ", end="")

if ff_points == original_points2:
    print("[PASS]")
else:
    print(f"[FAIL] - Point count changed!")

# Test 3: Combined modifications
print("\n" + "-"*70)
print("Test 3: Combined Voc+FF Modification")
print("-"*70)

analyzer3 = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)
original_points3 = len(analyzer3.voltage)

analyzer3.modify_voc(5.0)
points_after_voc = len(analyzer3.voltage)

analyzer3.modify_ff(10.0)
points_after_both = len(analyzer3.voltage)

print(f"  Original: {original_points3} points")
print(f"  After Voc: {points_after_voc} points")
print(f"  After FF: {points_after_both} points")
print(f"  All same? ", end="")

if original_points3 == points_after_voc == points_after_both:
    print("[PASS]")
else:
    print(f"[FAIL] - Point count changed!")

# Test 4: Export verification
print("\n" + "-"*70)
print("Test 4: Export Data Point Count")
print("-"*70)

output_file = r"d:\Desktop\cloud code starter\test_point_count_export.txt"
analyzer3.export_data(output_file)

# Read back and count lines
with open(output_file, 'r') as f:
    lines = f.readlines()

# Subtract 2 for headers
data_lines = len([l for l in lines if l.strip() and not l.startswith('[') and 'Voltage' not in l])

print(f"\n  Points in exported file: {data_lines}")
print(f"  Original points: {original_points3}")
print(f"  Match? ", end="")

if data_lines == original_points3:
    print("[PASS]")
else:
    print(f"[FAIL] - Exported {data_lines} but original had {original_points3}!")

# Summary
print("\n" + "="*70)
print("SUMMARY")
print("="*70)

all_pass = (
    voc_points == original_points and
    ff_points == original_points2 and
    original_points3 == points_after_voc == points_after_both and
    data_lines == original_points3
)

if all_pass:
    print("\n  All tests PASSED!")
    print("  Modified data maintains same point count as original.")
else:
    print("\n  Some tests FAILED!")
    print("  Point count constraint may not be properly enforced.")

print("="*70)
