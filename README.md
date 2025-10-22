# Cell2Sentence Enhanced: Easy-to-use Single-cell Analysis With LLMs

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/release/python-380/)
[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC_BY--NC--ND_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/)

**An enhanced, user-friendly version of Cell2Sentence for applying Large Language Models to single-cell transcriptomics.**

This is an improved version of the original [Cell2Sentence](https://github.com/vandijklab/cell2sentence) framework, designed to make single-cell analysis with LLMs accessible to researchers without extensive programming experience.

## 🚀 What's New in Enhanced Version

### **Easy Installation**
```bash
pip install cell2sentence-enhanced[all]
```

### **Web-Based GUI (New!)**
```bash
# Launch the GUI - no coding required!
c2s gui

# Or with sharing enabled for remote access
c2s gui --share
```

### **Command Line Interface**
```bash
# Quick start with sample data
c2s quickstart --sample-data

# One-command preprocessing
c2s preprocess data/raw_counts.h5ad

# One-command prediction
c2s predict data/processed.h5ad

# Validate your data
c2s validate data/raw_counts.h5ad
```

### **High-level Python API**
```python
import cell2sentence as cs

# One-function workflows
predictions = cs.quick_cell_type_prediction("data.h5ad")
embeddings = cs.embed_cells("data.h5ad")
synthetic_cells = cs.generate_cells("T cell", n_cells=10)
```

### **Configuration Files**
```yaml
# c2s_config.yaml
model:
  name: "vandijklab/C2S-Pythia-410m-cell-type-prediction"
data:
  input_path: "data/raw_counts.h5ad"
tasks:
  - cell_type_prediction
```

## 🎯 Key Improvements

✅ **Web-Based GUI**: Beautiful interface, no coding required  
✅ **Simplified Installation**: Single pip command with optional dependencies  
✅ **Command Line Interface**: No coding required for common workflows  
✅ **Auto-preprocessing**: Intelligent data validation and preprocessing  
✅ **Configuration Files**: YAML configs for reproducible workflows  
✅ **Better Error Messages**: Helpful suggestions when things go wrong  
✅ **One-function APIs**: Complex workflows in single function calls  
✅ **Data Validation**: Check if your data is ready for C2S  
✅ **Model Management**: Easy model discovery and loading  

## 📦 Installation

### Simple Installation
```bash
pip install cell2sentence-enhanced[all]
```

### Development Installation
```bash
git clone https://github.com/mhendzel2/cell2sentence-enhanced.git
cd cell2sentence-enhanced
pip install -e .[dev]
```

## 🏃‍♂️ Quick Start

### Option 1: Web GUI (Easiest - No Coding!)

```bash
# Install with GUI support
pip install cell2sentence-enhanced[gui]

# Launch the web interface
c2s gui

# Open your browser to http://127.0.0.1:7860
# Upload your data, click buttons, done! 🎉
```

**GUI Features:**
- 📤 Drag-and-drop file upload
- ✅ Automatic data validation
- 🔄 One-click preprocessing
- 🧠 Cell type prediction
- 📊 Interactive results display
- 💾 Download predictions as CSV

### Option 2: Command Line (No Coding Required)

```bash
# Set up tutorial environment
c2s quickstart --sample-data

# Validate your data format
c2s validate data/raw_counts.h5ad

# Preprocess data
c2s preprocess data/raw_counts.h5ad --output data/processed.h5ad

# Predict cell types
c2s predict data/processed.h5ad --output predictions.csv

# List available models
c2s models
```

### Option 3: Python API (Simple Functions)

```python
import cell2sentence as cs

# Automatic preprocessing
stats = cs.auto_preprocess_data(
    "data/raw_counts.h5ad", 
    "data/processed.h5ad"
)

# One-line cell type prediction
predictions = cs.quick_cell_type_prediction("data/processed.h5ad")

# Validate data format
validation = cs.validate_data("data/raw_counts.h5ad")
if not validation['is_valid']:
    suggestions = cs.suggest_preprocessing("data/raw_counts.h5ad")
    print("Suggested preprocessing:", suggestions)

# Launch GUI from Python
cs.launch_gui()  # Opens web interface
```

### Option 4: Configuration-driven Workflow

```python
# Load configuration and run workflow
import yaml
with open('c2s_config.yaml') as f:
    config = yaml.safe_load(f)

# Run based on config
cs.run_workflow(config)
```

## 📚 Tutorials & Examples

| Tutorial | Description | Complexity |
|----------|-------------|------------|
| **CLI Quickstart** | Command-line workflow | ⭐ Beginner |
| **Python API Guide** | High-level Python functions | ⭐⭐ Easy |
| **Configuration Guide** | YAML-based workflows | ⭐⭐ Easy |
| **Advanced Customization** | Custom models and prompts | ⭐⭐⭐ Advanced |

## 🛠️ Available Models

| Model | Task | Size | Command |
|-------|------|------|---------|
| C2S-Pythia-410M-prediction | Cell Type Prediction | 410M | `c2s predict --model cell-type-prediction` |
| C2S-Pythia-410M-generation | Cell Generation | 410M | `c2s generate --model cell-generation` |
| C2S-Scale-1B | Foundation Model | 1B | `c2s predict --model foundation` |

## 🔧 Common Workflows

### Cell Type Prediction
```bash
c2s preprocess data.h5ad && c2s predict data_preprocessed.h5ad
```

### Cell Generation
```bash
c2s generate --cell-type "T cell" --count 10 --model cell-generation
```

### Data Validation
```bash
c2s validate data.h5ad  # Check if data is ready for C2S
```

### Batch Processing
```bash
for file in data/*.h5ad; do
    c2s predict "$file" --output "predictions/$(basename $file .h5ad)_pred.csv"
done
```

## 🆘 Getting Help

### Built-in Help
```bash
c2s --help                    # General help
c2s predict --help           # Specific command help
c2s models                   # List available models
```

### Common Issues

**"Data not ready for C2S"**
```bash
c2s validate data.h5ad       # Check what's wrong
c2s preprocess data.h5ad     # Auto-fix most issues
```

**"Model not found"**
```bash
c2s models                   # See available models
```

**"Import errors"**
```bash
pip install cell2sentence-enhanced[all]  # Install all dependencies
```

## 🔬 Scientific Background



## � Scientific Background

This enhanced version is based on the original [Cell2Sentence framework](https://github.com/vandijklab/cell2sentence) from the van Dijk Lab:

- **Original Paper**: [Cell2sentence: Teaching large language models the language of biology](https://www.biorxiv.org/content/10.1101/2023.09.11.557287v4)
- **Latest Research**: [Scaling Large Language Models for Next-Generation Single-Cell Analysis](https://www.biorxiv.org/content/10.1101/2025.04.14.648850v2)

### Core Methodology
Cell2Sentence transforms single-cell gene expression data into "cell sentences" - space-separated gene names ordered by expression level. This allows Large Language Models to process transcriptomic data as natural language.

### Key Features
- 🧬 **Gene Expression → Text**: Convert scRNA-seq data to interpretable sentences
- 🤖 **LLM-powered Analysis**: Leverage pre-trained language models for biology
- 🔬 **Multiple Tasks**: Cell type prediction, generation, embedding, and more
- 📊 **Scale**: Handle datasets from hundreds to millions of cells

## 🏆 Original Accomplishments

The original Cell2Sentence framework demonstrated:
- Cell type prediction with state-of-the-art accuracy
- Synthetic cell generation conditioned on cell types
- Cross-dataset transfer learning
- Multi-modal analysis combining text and transcriptomics

## 📈 Enhancement Goals

This enhanced version aims to:
- **Lower the barrier to entry** for computational biologists
- **Simplify workflows** with automation and intelligent defaults
- **Improve reproducibility** with configuration management
- **Expand accessibility** through CLI and high-level APIs

## 🤝 Contributing

We welcome contributions to make Cell2Sentence even more accessible:

1. **Report Issues**: Found a bug or have a feature request?
2. **Improve Documentation**: Help others learn C2S
3. **Add Workflows**: Contribute common analysis patterns
4. **Optimize Performance**: Make C2S faster and more efficient

## 📄 Citation

If you use Cell2Sentence Enhanced in your research, please cite the original papers:

```bibtex
@article{levine2023cell2sentence,
  title={Cell2sentence: Teaching large language models the language of biology},
  author={Levine, Daniel and L{\'e}vy, Sacha and Rizvi, Syed Asad and others},
  journal={bioRxiv},
  year={2023},
  publisher={Cold Spring Harbor Laboratory}
}

@article{levine2025scaling,
  title={Scaling Large Language Models for Next-Generation Single-Cell Analysis},
  author={Levine, Daniel and L{\'e}vy, Sacha and Rizvi, Syed Asad and others},
  journal={bioRxiv},
  year={2025},
  publisher={Cold Spring Harbor Laboratory}
}
```

## ⚖️ License

This project maintains the same license as the original Cell2Sentence:
- **Code**: CC BY-NC-ND 4.0 (Attribution-NonCommercial-NoDerivatives)
- **Models**: Available through Hugging Face with respective licenses

## 🙏 Acknowledgments

- **Original Cell2Sentence Team**: van Dijk Lab at Yale University
- **Hugging Face**: For model hosting and transformers library
- **Scanpy Community**: For single-cell analysis infrastructure
- **Open Source Community**: For the tools that make this possible

---

**Made with ❤️ for the computational biology community**

*This enhanced version aims to make the powerful Cell2Sentence methodology accessible to researchers everywhere, regardless of their programming experience.*
