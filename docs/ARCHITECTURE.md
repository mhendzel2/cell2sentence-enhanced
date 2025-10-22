# Cell2Sentence Enhanced - Architecture Overview

## 📐 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACES                           │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Web GUI    │  │     CLI      │  │  Python API  │      │
│  │  (Gradio)    │  │   (Typer)    │  │  (Direct)    │      │
│  │              │  │              │  │              │      │
│  │ • Upload     │  │ • c2s gui    │  │ • import cs  │      │
│  │ • Click      │  │ • c2s predict│  │ • cs.predict │      │
│  │ • Download   │  │ • c2s prep   │  │ • cs.validate│      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                 │                  │               │
└─────────┼─────────────────┼──────────────────┼───────────────┘
          │                 │                  │
          └─────────────────┼──────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                   HIGH-LEVEL WORKFLOWS                       │
│                    (workflows.py)                            │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  • quick_cell_type_prediction()                              │
│  • auto_preprocess_data()                                    │
│  • validate_data()                                           │
│  • suggest_preprocessing()                                   │
│  • embed_cells()                                             │
│  • generate_cells()                                          │
│                                                               │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                     CORE MODULES                             │
│              (Original Cell2Sentence)                        │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │  CSData    │  │  CSModel   │  │   Tasks    │            │
│  │            │  │            │  │            │            │
│  │ • Convert  │  │ • Load     │  │ • Predict  │            │
│  │ • Vocab    │  │ • Train    │  │ • Generate │            │
│  │ • Arrow    │  │ • Infer    │  │ • Embed    │            │
│  └─────┬──────┘  └─────┬──────┘  └─────┬──────┘            │
│        │               │               │                    │
└────────┼───────────────┼───────────────┼────────────────────┘
         │               │               │
┌────────▼───────────────▼───────────────▼────────────────────┐
│                  DEPENDENCIES                                │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  • transformers (Hugging Face models)                        │
│  • torch (PyTorch backend)                                   │
│  • scanpy/anndata (Single-cell data)                         │
│  • gradio (Web interface)                                    │
│  • typer/click (CLI)                                         │
│  • pandas/numpy (Data processing)                            │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

### GUI Workflow
```
User Upload → Validate → Preprocess → Predict → Download
     │           │           │           │          │
     ↓           ↓           ↓           ↓          ↓
  H5AD File   Check OK?   Normalize   CSModel   Results.csv
                 │           │           │
                 ↓           ↓           ↓
            Suggestions   Filter    Cell Types
```

### CLI Workflow
```
$ c2s validate data.h5ad
     ↓
  Validation Report
     
$ c2s preprocess data.h5ad
     ↓
  processed_data.h5ad
     
$ c2s predict processed_data.h5ad
     ↓
  predictions.csv
```

### Python API Workflow
```python
# Simplified workflow
predictions = cs.quick_cell_type_prediction("data.h5ad")

# Detailed workflow
validation = cs.validate_data("data.h5ad")
if not validation['is_valid']:
    cs.auto_preprocess_data("data.h5ad", "processed.h5ad")
predictions = cs.quick_cell_type_prediction("processed.h5ad")
```

## 🎯 Component Details

### 1. Web GUI (gui.py)
- **Technology**: Gradio 4.0+
- **Purpose**: Visual interface for non-programmers
- **Features**:
  - File upload/download
  - Progress indicators
  - Interactive forms
  - Results visualization

### 2. CLI (cli.py)
- **Technology**: Typer + Rich
- **Purpose**: Command-line automation
- **Commands**:
  - `c2s gui` - Launch GUI
  - `c2s validate` - Check data
  - `c2s preprocess` - Process data
  - `c2s predict` - Run predictions
  - `c2s models` - List models

### 3. High-Level API (workflows.py)
- **Purpose**: Simplified Python functions
- **Functions**:
  - One-line prediction
  - Auto-preprocessing
  - Data validation
  - Cell generation

### 4. Core Modules (original)
- **CSData**: Data management
- **CSModel**: Model operations
- **Tasks**: Specific ML tasks
- **Utils**: Helper functions

## 🔌 Extension Points

### Adding New Tasks
```python
# workflows.py
def new_custom_task(data_path, **kwargs):
    # Load data
    # Process with CSModel
    # Return results
    pass

# cli.py
@app.command()
def custom():
    """New custom task"""
    from .workflows import new_custom_task
    # CLI implementation
```

### Adding New Models
```python
# Just add to model dropdown in gui.py:
model_dropdown = gr.Dropdown(
    choices=[
        "existing/model",
        "your/new-model",  # Add here
    ]
)
```

### Custom Preprocessing
```python
# workflows.py
def custom_preprocess(adata, **params):
    # Custom filtering
    # Custom normalization
    return processed_adata
```

## 📦 Package Structure

```
cell2sentence-enhanced/
├── src/cell2sentence/
│   ├── __init__.py          # Package entry point
│   ├── cli.py               # CLI commands (NEW)
│   ├── gui.py               # Web interface (NEW)
│   ├── workflows.py         # High-level API (NEW)
│   ├── csdata.py            # Data handling (ORIGINAL)
│   ├── csmodel.py           # Model ops (ORIGINAL)
│   ├── tasks.py             # ML tasks (ORIGINAL)
│   └── utils.py             # Utilities (ORIGINAL)
├── examples/
│   └── quick_start.py       # Example scripts (NEW)
├── docs/
│   └── GUI_GUIDE.md         # GUI documentation (NEW)
├── launch_gui.py            # Standalone launcher (NEW)
├── c2s_config.yaml          # Config template (NEW)
└── setup.cfg                # Package config (ENHANCED)
```

## 🚀 Deployment Options

### Local Development
```bash
pip install -e .
c2s gui
```

### Production Install
```bash
pip install cell2sentence-enhanced[all]
c2s gui --host 0.0.0.0
```

### Docker Container
```dockerfile
FROM python:3.8
RUN pip install cell2sentence-enhanced[gui]
EXPOSE 7860
CMD ["c2s", "gui", "--host", "0.0.0.0"]
```

### Cloud Deployment
```bash
# AWS/GCP/Azure
c2s gui --host 0.0.0.0 --port 80 --share
```

## 🔒 Security Model

```
┌──────────────────────────────────────┐
│        User's Browser                 │
└────────────┬─────────────────────────┘
             │ HTTP
             ↓
┌──────────────────────────────────────┐
│     Gradio Server (local)            │
│     • localhost:7860 (default)       │
│     • No external access             │
└────────────┬─────────────────────────┘
             │ Local
             ↓
┌──────────────────────────────────────┐
│     Cell2Sentence Core                │
│     • Process data locally           │
│     • No data sent externally        │
└──────────────────────────────────────┘
```

**With --share:**
```
User → Gradio Tunnel → Your Server → C2S Core
       (Public URL)     (Your Machine)
```

## 📊 Performance Considerations

### Memory Usage
- **GUI**: +200MB (Gradio overhead)
- **Model**: 410M model ~2GB RAM
- **Data**: Depends on dataset size

### Processing Time
- **Validation**: < 1 second
- **Preprocessing**: ~1-5 min for 10K cells
- **Prediction**: ~2-10 min for 10K cells (CPU)

### Optimization Tips
- Use GPU for faster inference
- Increase batch size on powerful machines
- Reduce batch size for limited RAM
- Use CLI for large-scale processing

---

**Architecture designed for maximum accessibility while maintaining scientific rigor**