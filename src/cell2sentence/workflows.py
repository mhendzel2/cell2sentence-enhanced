"""
High-level workflow functions for easy Cell2Sentence usage
"""

import os
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional, Dict, Any, List
import warnings

try:
    import anndata
    import scanpy as sc
    from . import CSData, CSModel
    from .tasks import predict_cell_types_of_data
    from .utils import generate_vocabulary, generate_sentences
except ImportError as e:
    warnings.warn(f"Some dependencies not available: {e}")


def auto_preprocess_data(
    input_path: str,
    output_path: str,
    min_genes: int = 200,
    min_cells: int = 3,
    normalize: bool = True,
    log_base: float = 10.0
) -> Dict[str, Any]:
    """
    Automatic preprocessing of single-cell data for Cell2Sentence
    
    Args:
        input_path: Path to input H5AD file
        output_path: Path to save preprocessed data
        min_genes: Minimum genes per cell
        min_cells: Minimum cells per gene
        normalize: Whether to apply normalization
        log_base: Base for log transformation (10 for C2S compatibility)
    
    Returns:
        Dictionary with preprocessing statistics
    """
    
    # Load data
    adata = anndata.read_h5ad(input_path)
    original_shape = adata.shape
    
    # Basic filtering
    sc.pp.filter_cells(adata, min_genes=min_genes)
    sc.pp.filter_genes(adata, min_cells=min_cells)
    
    # Calculate QC metrics
    adata.var['mt'] = adata.var_names.str.startswith('MT-')
    sc.pp.calculate_qc_metrics(adata, percent_top=None, log1p=False, inplace=True)
    
    if normalize:
        # Normalize to 10k reads per cell
        sc.pp.normalize_total(adata, target_sum=1e4)
        
        # Log transform with specified base (base 10 for C2S)
        if log_base == 10:
            adata.X = np.log10(adata.X + 1)
        else:
            sc.pp.log1p(adata)
    
    # Save preprocessed data
    adata.write(output_path)
    
    return {
        'n_cells': adata.n_obs,
        'n_genes': adata.n_vars,
        'original_shape': original_shape,
        'filtered_cells': original_shape[0] - adata.n_obs,
        'filtered_genes': original_shape[1] - adata.n_vars
    }


def quick_cell_type_prediction(
    data_path: str,
    model_name: Optional[str] = None,
    batch_size: int = 32,
    output_path: Optional[str] = None
) -> pd.DataFrame:
    """
    One-function cell type prediction
    
    Args:
        data_path: Path to preprocessed H5AD file
        model_name: Hugging Face model name or path
        batch_size: Batch size for prediction
        output_path: Optional path to save results
    
    Returns:
        DataFrame with predictions
    """
    
    if model_name is None:
        model_name = "vandijklab/C2S-Pythia-410m-cell-type-prediction"
    
    # Load data
    adata = anndata.read_h5ad(data_path)
    
    # Convert to CSData format
    vocab = generate_vocabulary(adata)
    
    # Create temporary arrow dataset
    temp_dir = Path(data_path).parent / "temp_c2s_data"
    temp_dir.mkdir(exist_ok=True)
    
    cs_data = CSData.adata_to_arrow(
        adata,
        sentence_delimiter=' ',
        label_col_names=['cell_type'] if 'cell_type' in adata.obs.columns else None
    )
    
    # Load model
    model = CSModel(model_name)
    
    # Make predictions
    predictions = predict_cell_types_of_data(
        model=model,
        data=cs_data,
        batch_size=batch_size
    )
    
    # Create results DataFrame
    results_df = pd.DataFrame({
        'cell_id': adata.obs.index,
        'predicted_cell_type': predictions,
        'original_cell_type': adata.obs.get('cell_type', 'Unknown')
    })
    
    if output_path:
        results_df.to_csv(output_path, index=False)
    
    # Cleanup
    import shutil
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    
    return results_df


def validate_data(data_path: str) -> Dict[str, Any]:
    """
    Validate if data is ready for Cell2Sentence
    
    Args:
        data_path: Path to H5AD file
    
    Returns:
        Dictionary with validation results
    """
    
    adata = anndata.read_h5ad(data_path)
    
    # Check data properties
    is_raw = adata.X.max() > 20  # Raw counts typically much higher
    is_log_transformed = adata.X.max() < 10  # Log data typically < 10
    has_gene_names = not adata.var_names.str.startswith('ENSG').all()
    
    # Check for required metadata
    has_cell_types = 'cell_type' in adata.obs.columns
    
    # Determine if ready for C2S
    is_ready = is_log_transformed and has_gene_names
    
    return {
        'is_valid': is_ready,
        'summary': {
            'n_cells': adata.n_obs,
            'n_genes': adata.n_vars,
            'is_raw_counts': is_raw,
            'is_log_transformed': is_log_transformed,
            'has_gene_names': has_gene_names,
            'has_cell_types': has_cell_types,
            'max_expression': adata.X.max(),
            'sparsity': (adata.X == 0).sum() / adata.X.size
        }
    }


def suggest_preprocessing(data_path: str) -> List[str]:
    """
    Suggest preprocessing steps based on data analysis
    
    Args:
        data_path: Path to H5AD file
    
    Returns:
        List of suggested preprocessing steps
    """
    
    validation = validate_data(data_path)
    suggestions = []
    
    if validation['summary']['is_raw_counts']:
        suggestions.append("Apply normalization (normalize to 10k reads per cell)")
        suggestions.append("Apply log10 transformation")
    
    if not validation['summary']['has_gene_names']:
        suggestions.append("Convert Ensembl IDs to gene symbols")
    
    if validation['summary']['n_genes'] > 5000:
        suggestions.append("Consider filtering to highly variable genes")
    
    if validation['summary']['sparsity'] > 0.95:
        suggestions.append("Data is very sparse - consider additional filtering")
    
    if not validation['summary']['has_cell_types']:
        suggestions.append("Add cell type annotations if available")
    
    return suggestions


def quick_start_tutorial(download_data: bool = True, output_dir: str = "./c2s_tutorial") -> None:
    """
    Interactive tutorial setup
    
    Args:
        download_data: Whether to download sample data
        output_dir: Directory to create tutorial files
    """
    
    tutorial_dir = Path(output_dir)
    tutorial_dir.mkdir(exist_ok=True)
    
    # Create sample configuration
    config_content = """# Cell2Sentence Enhanced Configuration
model:
  name: "vandijklab/C2S-Pythia-410m-cell-type-prediction"
  cache_dir: "./models"

data:
  input_path: "data/raw_counts.h5ad"
  output_path: "data/processed.h5ad"

preprocessing:
  min_genes: 200
  min_cells: 3
  normalize_method: "log10"

tasks:
  - cell_type_prediction
"""
    
    with open(tutorial_dir / "config.yaml", 'w') as f:
        f.write(config_content)
    
    # Create example script
    script_content = """#!/usr/bin/env python3
\"\"\"
Example Cell2Sentence Enhanced workflow
\"\"\"

import cell2sentence as cs
from cell2sentence.workflows import (
    auto_preprocess_data,
    quick_cell_type_prediction,
    validate_data
)

# 1. Validate your data
validation = validate_data("data/raw_counts.h5ad")
print("Data validation:", validation['is_valid'])

# 2. Preprocess if needed
if not validation['is_valid']:
    stats = auto_preprocess_data(
        "data/raw_counts.h5ad",
        "data/processed.h5ad"
    )
    print(f"Processed {stats['n_cells']} cells")

# 3. Predict cell types
predictions = quick_cell_type_prediction("data/processed.h5ad")
print(predictions.head())
"""
    
    with open(tutorial_dir / "example_workflow.py", 'w') as f:
        f.write(script_content)
    
    print(f"Tutorial files created in {tutorial_dir}")
    print("1. Edit config.yaml with your data paths")
    print("2. Run: python example_workflow.py")
    print("3. Or use CLI: c2s preprocess data/raw_counts.h5ad")


def embed_cells(
    data_path: str,
    model_name: Optional[str] = None,
    layer: str = "last_hidden_state"
) -> np.ndarray:
    """
    Generate cell embeddings using Cell2Sentence model
    
    Args:
        data_path: Path to preprocessed H5AD file
        model_name: Model name or path
        layer: Which layer to extract embeddings from
    
    Returns:
        Cell embeddings array
    """
    
    if model_name is None:
        model_name = "vandijklab/C2S-Pythia-410m-cell-type-prediction"
    
    # Load data and model
    adata = anndata.read_h5ad(data_path)
    model = CSModel(model_name)
    
    # Convert to cell sentences
    vocab = generate_vocabulary(adata)
    sentences = generate_sentences(adata, vocab)
    
    # Get embeddings
    embeddings = model.get_embeddings(sentences, layer=layer)
    
    return embeddings


def generate_cells(
    cell_type: str,
    n_cells: int = 10,
    model_name: Optional[str] = None,
    temperature: float = 1.0
) -> pd.DataFrame:
    """
    Generate synthetic cells conditioned on cell type
    
    Args:
        cell_type: Target cell type
        n_cells: Number of cells to generate
        model_name: Generation model name
        temperature: Sampling temperature
    
    Returns:
        DataFrame with generated cell sentences
    """
    
    if model_name is None:
        model_name = "vandijklab/C2S-Pythia-410m-cell-type-conditioned-cell-generation"
    
    model = CSModel(model_name)
    
    # Generate cell sentences
    generated_sentences = []
    for i in range(n_cells):
        sentence = model.generate_cell(
            cell_type=cell_type,
            temperature=temperature
        )
        generated_sentences.append(sentence)
    
    return pd.DataFrame({
        'cell_id': [f"generated_{i}" for i in range(n_cells)],
        'cell_type': cell_type,
        'cell_sentence': generated_sentences
    })