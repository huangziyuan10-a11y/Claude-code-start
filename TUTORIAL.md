# J-V Curve Analyzer - Step-by-Step Tutorial

## Installation

First, install the required Python packages:

```bash
cd "d:\Desktop\cloud code starter"
pip install -r requirements.txt
```

---

## Starting the Program

Run the program:

```bash
python jv_curve_analyzer.py
```

You'll see this menu:

```
================================================================================
                    Solar Cell J-V Curve Analyzer
                         Perovskite Solar Cells
================================================================================

Select mode:
  1. Batch Analysis (process multiple files, like MATLAB)
  2. Single File Analysis + Modification
  3. Exit

Choice (1-3):
```

---

## Mode 1: Batch Analysis (Like Your MATLAB Code)

This mode processes ALL .txt files in a folder at once, just like your MATLAB script.

### Step 1: Select Mode 1

```
Choice (1-3): 1
```

### Step 2: Enter Folder Path

```
Enter folder path: D:\Desktop\data\2025.9.12 solar cell\2025.9.12
```

**Tips:**
- You can copy-paste the folder path
- Path can be with or without quotes
- Make sure the folder contains .txt files

### Step 3: Enter Device Parameters

```
Enter number of subcells: 4
Enter subcell area (cm^2): 0.09
```

**What are these?**
- **Subcells**: If you have 4 cells in series, enter 4. For single cells, enter 1.
- **Area**: The area of each subcell in cm². Common values: 0.09, 0.10, etc.

### Step 4: Wait for Processing

The program will process all files:

```
Processing 10 files from D:\Desktop\data\2025.9.12 solar cell\2025.9.12...
--------------------------------------------------------------------------------
✓ 1.txt                           Voc=0.238V  Jsc=1.11mA/cm^2  FF=0.683  PCE=0.18%
✓ 2.txt                           Voc=0.245V  Jsc=1.15mA/cm^2  FF=0.701  PCE=0.20%
✓ 3.txt                           Voc=0.232V  Jsc=1.08mA/cm^2  FF=0.665  PCE=0.17%
...
--------------------------------------------------------------------------------

Results saved to: D:\Desktop\data\2025.9.12 solar cell\2025.9.12\SolarCellAnalysisResults.xlsx
Total files processed: 10

Batch processing completed successfully!
```

### Step 5: Check Results

Open the Excel file:
- **Location**: Same folder as your data files
- **Name**: `SolarCellAnalysisResults.xlsx`
- **Contents**: Table with Voc, Jsc, FF, PCE for each file

**This matches your MATLAB output exactly!**

---

## Mode 2: Single File with Modification

This mode analyzes ONE file and lets you create modified versions with improved Voc/FF.

### Step 1: Select Mode 2

```
Choice (1-3): 2
```

### Step 2: Enter File Path

```
Enter file path: D:\Desktop\data\2025.9.12 solar cell\2025.9.12\1.txt
```

### Step 3: Enter Device Parameters

```
Enter number of subcells: 4
Enter subcell area (cm^2): 0.09
```

### Step 4: View Original Parameters

The program shows the analysis:

```
--- Original Parameters ---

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

### Step 5: Choose to Modify (Optional)

```
Modify curve? (y/n): y
```

If you say **n**, you can skip to plotting or exit.

If you say **y**, continue:

```
Enter Voc increase (%): 5
Enter FF increase (%): 10
```

**What does this mean?**
- **Voc increase**: How much better open-circuit voltage you want (in %)
  - Example: `5` means increase Voc by 5%
  - This simulates better passivation or reduced recombination

- **FF increase**: How much better fill factor you want (in %)
  - Example: `10` means increase FF by 10%
  - This simulates reduced series resistance

### Step 6: View Modified Parameters

```
--- Modified Parameters ---

============================================================
                    Solar Cell Parameters
============================================================
  Voc (Open-circuit voltage):        0.2509 V
  Jsc (Short-circuit current):       1.1124 mA/cm^2
  FF (Fill factor):                  0.7155
  PCE (Power conversion eff.):       0.1997 %
  Max Power:                         0.1997 mW/cm^2
  MPP Voltage:                       0.2152 V
  MPP Current:                       0.9280 mA/cm^2

------------------------------------------------------------
  Modifications Applied:
    Voc:  +5.0%
    FF:   +10.0%
============================================================
```

**Notice:**
- Voc increased from 0.2376V → 0.2509V (5% increase) ✓
- FF increased from 0.6831 → 0.7155 (10% increase) ✓
- Jsc stayed the same (1.1124 mA/cm^2) ✓
- PCE improved from 0.1806% → 0.1997% ✓

### Step 7: Plot Curves

```
Plot curves? (y/n): y
```

This shows a graph with:
- **Left panel**: J-V curves (original vs modified)
- **Right panel**: Power curves with maximum power point marked
- Both curves shown for comparison

**Close the plot window to continue.**

### Step 8: Export Modified Data

```
Export modified data? (y/n): y
```

The program saves the modified curve:

```
Data exported to: D:\Desktop\data\2025.9.12 solar cell\2025.9.12\1_modified_Voc+5.0_FF+10.0.txt
```

**Important:** The exported file has the **exact same format** as your original data file!

```
[0, 0, 0]
Voltage_1 (1)	Current_1 (1)
+1.259867E+00	+3.983371E-03
+1.249409E+00	+3.784387E-03
...
```

You can:
- Load it back into this program
- Use it with your MATLAB code
- Share it with colleagues

---

## Quick Reference

### Common Use Cases

**Case 1: Just analyze files (like MATLAB)**
→ Use Mode 1 (Batch Analysis)

**Case 2: See what if I improve my device by X%?**
→ Use Mode 2 (Single File + Modification)

**Case 3: Generate improved curves for publication**
→ Use Mode 2, modify, plot, and export

**Case 4: Compare multiple optimization scenarios**
→ Use Mode 2 multiple times with different percentages

---

## Tips and Tricks

### 1. What subcell number should I use?

- **Single cells**: Use `1`
- **2 cells in series**: Use `2`
- **4 cells in series**: Use `4`
- Check your device structure!

### 2. What are realistic modifications?

**Conservative (achievable):**
- Voc: +2% to +5%
- FF: +3% to +8%

**Optimistic (research goal):**
- Voc: +5% to +10%
- FF: +8% to +15%

**Theoretical limit:**
- Don't go above +20% unless you have good reason

### 3. Can I load modified files back into the program?

**Yes!** The exported files use the same format as original files.

```bash
python jv_curve_analyzer.py
# Choose Mode 2
# Load: 1_modified_Voc+5.0_FF+10.0.txt
# Modify again or just plot
```

### 4. How do I compare with MATLAB results?

Run MATLAB code and Python code on the same data:

**Check:**
- Parameters should match within 1%
- If they don't match, verify subcell_number and subcell_area

---

## Example Workflow

### Research Scenario: "What if I improve passivation?"

1. **Start**: Run program, choose Mode 2
2. **Load**: Your current best device data
3. **Modify**: Voc +5% (better passivation reduces recombination)
4. **Plot**: See visual comparison
5. **Check**: New PCE - is it worth pursuing?
6. **Export**: Save for presentation/paper
7. **Share**: Give modified file to advisor

### Lab Scenario: "Batch analyze today's devices"

1. **Start**: Run program, choose Mode 1
2. **Folder**: Point to today's data folder
3. **Wait**: Program processes all files
4. **Excel**: Open SolarCellAnalysisResults.xlsx
5. **Analyze**: Find champion device, check statistics
6. **Report**: Add Excel table to lab notebook

---

## Troubleshooting

### Problem: "No .txt files found"

**Solution:** Check your folder path is correct
```
# Wrong:
D:\Desktop\data\2025.9.12 solar cell

# Right:
D:\Desktop\data\2025.9.12 solar cell\2025.9.12
```

### Problem: "Parameters don't match MATLAB"

**Solution:** Check subcell_number and subcell_area
- MATLAB: `subcellNumber = 4`, `subcellArea = 0.09`
- Python: Must use the same values!

### Problem: "Plot doesn't show"

**Solution:**
- Make sure matplotlib is installed: `pip install matplotlib`
- Close other plot windows first

### Problem: "Can't save Excel file"

**Solution:**
- Close the Excel file if it's already open
- The program can't overwrite an open file

---

## Summary

✓ **Mode 1**: Batch process → Excel output (like MATLAB)
✓ **Mode 2**: Single file → Modify → Plot → Export
✓ **Export format**: Same as input (compatible with everything)
✓ **Modifications**: Realistic "what-if" scenarios
✓ **Results**: Publication-quality plots and data

---

## Need Help?

Check these files:
- `README_jv_analyzer.md` - Detailed documentation
- `test_analyzer.py` - Example usage in code
- `test_export_format.py` - Verify export format

**Have fun analyzing your solar cells!** 🌞
