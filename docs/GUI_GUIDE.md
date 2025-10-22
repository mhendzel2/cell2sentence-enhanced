# Cell2Sentence Enhanced - GUI User Guide

## 🎨 Web Interface Guide

The Cell2Sentence Enhanced GUI provides a user-friendly web interface for single-cell analysis. No coding required!

### 🚀 Launching the GUI

**Method 1: Command Line**
```bash
c2s gui
```

**Method 2: Python Script**
```bash
python launch_gui.py
```

**Method 3: Python Code**
```python
import cell2sentence as cs
cs.launch_gui()
```

**With Options:**
```bash
# Share publicly (creates public URL)
c2s gui --share

# Custom port
c2s gui --port 8080

# Custom host (for network access)
c2s gui --host 0.0.0.0
```

### 📋 Step-by-Step Workflow

#### Step 1: Upload & Validate Data

1. **Upload File**
   - Click "Upload H5AD File"
   - Select your `.h5ad` file
   - Supports AnnData format with raw or normalized counts

2. **Validate**
   - Click "🔍 Validate Data"
   - Review validation status
   - Check if preprocessing is needed

**What you'll see:**
- ✅ Green: Data is ready!
- ⚠️ Yellow: Preprocessing recommended
- ❌ Red: Issues found

**Validation checks:**
- Number of cells and genes
- Data normalization status
- Gene name format
- Cell type annotations

#### Step 2: Preprocess Data (if needed)

1. **Configure Options**
   - **Minimum Genes per Cell**: Filter cells with too few genes (default: 200)
   - **Minimum Cells per Gene**: Filter genes expressed in too few cells (default: 3)
   - **Apply Normalization**: Normalize and log-transform data (recommended: ✓)

2. **Process**
   - Click "🔄 Preprocess Data"
   - Wait for completion
   - Review statistics

**Output:**
- Processed file saved automatically
- Shows filtered cell/gene counts
- Ready for prediction

#### Step 3: Predict Cell Types

1. **Select Model**
   - Choose from available models:
     - `C2S-Pythia-410m-cell-type-prediction` (recommended)
     - `C2S-Pythia-410m-diverse-tasks`
     - `C2S-Scale-1b`

2. **Adjust Batch Size**
   - Smaller batch (8-16): Less memory, slower
   - Medium batch (32): Balanced (recommended)
   - Larger batch (64-128): More memory, faster

3. **Predict**
   - Click "🧠 Predict Cell Types"
   - Wait for processing
   - View results

**Results Display:**
- Prediction status
- Top 10 cell types with counts
- Full results table (first 100 rows)
- Download button for complete results (CSV)

### 💾 Downloading Results

1. After prediction completes, find "Download Results (CSV)"
2. Click the download link
3. Save the CSV file
4. File contains:
   - `cell_id`: Cell identifiers
   - `predicted_cell_type`: Predicted cell type
   - `original_cell_type`: Original annotation (if available)

### 🎯 Tips for Best Results

**Data Preparation:**
- ✅ Use H5AD (AnnData) format
- ✅ Include gene symbols (not Ensembl IDs) in `var_names`
- ✅ Start with raw counts or preprocessed data
- ❌ Don't use data with only Ensembl IDs

**Preprocessing:**
- For raw counts: Enable normalization
- For preprocessed data: Disable normalization
- Adjust filters based on your data quality

**Model Selection:**
- **Cell type prediction only**: Use cell-type-prediction model
- **Multiple tasks**: Use diverse-tasks model
- **Large datasets**: Consider increasing batch size

**Performance:**
- Larger files take longer to upload
- Prediction time depends on cell count
- Use batch size 32-64 for most datasets
- Enable GPU if available (automatic)

### 🔧 Advanced Options

**Public Sharing:**
```bash
c2s gui --share
```
- Creates a public URL
- Share with collaborators
- Expires after 72 hours
- Use with caution (data security)

**Network Access:**
```bash
c2s gui --host 0.0.0.0 --port 8080
```
- Access from other devices on network
- Useful for lab servers
- Open browser to `http://<server-ip>:8080`

**Custom Configuration:**
```python
import cell2sentence as cs

cs.launch_gui(
    share=True,          # Public link
    server_port=7860,    # Custom port
    server_name="0.0.0.0"  # Network access
)
```

### ❓ Troubleshooting

**"GUI dependencies not installed"**
```bash
pip install cell2sentence-enhanced[gui]
```

**"Port already in use"**
```bash
c2s gui --port 8080  # Try different port
```

**Upload fails**
- Check file is valid H5AD format
- Ensure file size is reasonable (<1GB recommended)
- Try uploading from local drive, not network

**Validation fails**
- Check that gene symbols are in `adata.var_names`
- Verify data is not corrupted
- Try preprocessing even if validation fails

**Prediction takes too long**
- Reduce batch size
- Check if GPU is available
- Consider using CLI for very large datasets

**Results look wrong**
- Verify correct model selected
- Check if data was properly preprocessed
- Compare with known cell types (if available)

### 📞 Getting Help

**In the GUI:**
- Scroll down to "Tips" section
- Check "Resources" for links
- Review "Need Help?" section

**Command Line:**
```bash
c2s --help        # General help
c2s gui --help    # GUI-specific options
```

**Documentation:**
- GitHub: https://github.com/mhendzel2/cell2sentence-enhanced
- Original: https://github.com/vandijklab/cell2sentence

### 🎉 Example Workflow

Complete workflow from start to finish:

1. **Launch GUI**
   ```bash
   c2s gui
   ```

2. **Upload** your `cells.h5ad` file

3. **Validate** - Click validate button
   - If ✅ green: Skip to step 5
   - If ⚠️ yellow: Continue to step 4

4. **Preprocess** (if needed)
   - Keep default settings
   - Click preprocess button

5. **Predict**
   - Select model: `C2S-Pythia-410m-cell-type-prediction`
   - Click predict button

6. **Download** results as CSV

7. **Analyze** predictions in your favorite tool!

### 🔒 Security Notes

- **Local Use**: By default, GUI only accessible on your computer
- **Network Use**: Use `--host 0.0.0.0` for trusted networks only
- **Public Sharing**: `--share` creates public URL - use with caution
- **Data Privacy**: Your data stays on your machine (not sent to external servers)

### 🚀 Next Steps

After using the GUI:
- Export predictions for downstream analysis
- Try CLI for batch processing
- Explore Python API for customization
- Read tutorials for advanced features

---

**Made with ❤️ for the computational biology community**