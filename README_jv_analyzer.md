# Perovskite Solar Cell J-V Curve Analyzer

A Python program for analyzing J-V curves from perovskite solar cells with curve modification capabilities.

## Features

- **Batch Processing**: Process multiple J-V data files at once (like your MATLAB code)
- **Parameter Calculation**: Automatically calculates Voc, Jsc, FF, and PCE
- **Curve Modification**: Generate modified curves with improved Voc and FF
- **Visualization**: Publication-quality J-V and power curve plots
- **Excel Export**: Results exported to Excel format matching MATLAB output
- **Multi-cell Support**: Handles subcell arrays with configurable subcell number

## Installation

1. Install required Python packages:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install numpy matplotlib scipy pandas openpyxl
```

## Usage

### Option 1: Interactive Mode

Run the program interactively:
```bash
python jv_curve_analyzer.py
```

Then select from the menu:
- **Mode 1**: Batch Analysis (process entire folder like MATLAB)
- **Mode 2**: Single File Analysis with Modification
- **Mode 3**: Exit

### Option 2: Python Script

Use in your own Python scripts:

```python
from jv_curve_analyzer import JVCurveAnalyzer, JVBatchProcessor

# Single file analysis
analyzer = JVCurveAnalyzer('path/to/data.txt', subcell_number=4, subcell_area=0.09)
analyzer.display_parameters()

# Modify curve
analyzer.modify_voc(5.0)   # Increase Voc by 5%
analyzer.modify_ff(10.0)   # Increase FF by 10%
analyzer.display_parameters()

# Plot
analyzer.plot_curves(show_original=True)

# Export
analyzer.export_data('modified_data.txt')

# Batch processing
processor = JVBatchProcessor()
results = processor.process_folder('path/to/folder', subcell_number=4, subcell_area=0.09)
```

## Data Format

The program reads the same format as your MATLAB code:
- Tab-delimited text files
- Header lines (automatically skipped)
- Two columns: Voltage (V) and Current (A)
- Scientific notation format

Example:
```
[0, 0, 0]
Voltage_1 (1)	Current_1 (1)
+1.199873E+00	+5.078098E-03
+1.189913E+00	+4.824428E-03
...
```

## How It Works

### Parameter Calculations (Matching MATLAB)

1. **Voltage normalization**: `V = V_raw / subcell_number`
2. **Current conversion**: `J = -I_raw * 1000 / subcell_area` (converts A to mA/cm^2)
3. **Voc**: Interpolate to find voltage where J = 0
4. **Jsc**: Interpolate to find current density where V = 0
5. **FF**: `max_power / (Voc * |Jsc|)`
6. **PCE**: `|Jsc| * Voc * FF` (matches your MATLAB formula)

### Curve Modification Algorithms

**Voc Modification (Voltage Stretch Method)**:
- Stretches voltage axis proportionally
- Preserves current density shape
- Simulates reduced recombination

**FF Modification (Shape Optimization Method)**:
- Blends current curve with ideal rectangular curve
- Preserves Voc and Jsc endpoints
- Simulates reduced series resistance

## Example Output

```
============================================================
                    Solar Cell Parameters
============================================================
  Voc (Open-circuit voltage):        0.2376 V
  Jsc (Short-circuit current):       1.1124 mA/cm^2
  FF (Fill factor):                  0.6831
  PCE (Power conversion eff.):       0.1806 %
  Max Power:                         0.1806 mW/cm^2
  MPP Voltage:                       0.2025 V
  MPP Current:                       0.8918 mA/cm^2
============================================================
```

## Batch Processing

Batch mode processes all .txt files in a folder and creates:
- **SolarCellAnalysisResults.xlsx**: Summary table with parameters for all files

This matches your MATLAB workflow exactly!

## Files Created

- `jv_curve_analyzer.py` - Main program
- `requirements.txt` - Python dependencies
- `test_analyzer.py` - Test script with sample data
- `README_jv_analyzer.md` - This file

## Tips

1. **For multi-cell devices**: Set `subcell_number` to the number of cells in series
2. **For single cells**: Use `subcell_number=1`
3. **Typical subcell area**: 0.09 cm^2 (check your device specs)
4. **Realistic modifications**: Keep Voc/FF increases under 20% for physical realism

## Comparison with MATLAB Code

| Feature | MATLAB | Python |
|---------|--------|--------|
| Batch processing | ✓ | ✓ |
| Excel output | ✓ | ✓ |
| Parameter calculation | ✓ | ✓ |
| Multi-cell support | ✓ | ✓ |
| Curve modification | ✗ | ✓ |
| Visualization | ✗ | ✓ |
| Interactive mode | ✗ | ✓ |

## Troubleshooting

**Q: My parameters don't match MATLAB exactly**
A: Check that subcell_number and subcell_area match what you used in MATLAB

**Q: Plot doesn't show**
A: Make sure matplotlib is installed and you're not running in a headless environment

**Q: Excel file permission error**
A: Close the Excel file if it's open before running batch processing

## Contact

Created with Claude Code
Date: 2026-01-22

For issues or questions, refer to your MATLAB code for comparison.
