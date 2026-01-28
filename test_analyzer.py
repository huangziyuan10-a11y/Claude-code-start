#!/usr/bin/env python3
"""Quick test of JV Curve Analyzer with real data"""

from jv_curve_analyzer import JVCurveAnalyzer
from pathlib import Path

# Test with a real data file
test_file = r"d:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt"

if Path(test_file).exists():
    print("Testing JV Curve Analyzer with real data...")
    print(f"File: {test_file}\n")

    # Create analyzer (using subcell parameters from MATLAB code)
    analyzer = JVCurveAnalyzer(test_file, subcell_number=4, subcell_area=0.09)

    # Display original parameters
    print("="*60)
    print("ORIGINAL DATA:")
    analyzer.display_parameters()

    # Test modification
    print("\nApplying modifications: Voc +5%, FF +10%")
    analyzer.modify_voc(5.0)
    analyzer.modify_ff(10.0)

    print("\nMODIFIED DATA:")
    analyzer.display_parameters()

    print("\nTest completed successfully!")

else:
    print(f"Test file not found: {test_file}")
