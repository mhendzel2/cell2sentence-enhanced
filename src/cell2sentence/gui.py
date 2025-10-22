"""
Gradio-based GUI for Cell2Sentence Enhanced

This module provides a user-friendly web interface for Cell2Sentence workflows.
Launch with: c2s gui
"""

import gradio as gr
import pandas as pd
import numpy as np
from pathlib import Path
import tempfile
import os
from typing import Optional, Tuple
import warnings

try:
    import anndata
    import scanpy as sc
    from .workflows import (
        auto_preprocess_data,
        validate_data,
        suggest_preprocessing,
        quick_cell_type_prediction
    )
    from . import __version__
except ImportError as e:
    warnings.warn(f"Some dependencies not available: {e}")


def validate_file(file_path: str) -> Tuple[str, str]:
    """
    Validate uploaded H5AD file
    
    Returns:
        Tuple of (status_message, suggestions_text)
    """
    if not file_path or not Path(file_path).exists():
        return "❌ No file uploaded or file not found", ""
    
    try:
        validation = validate_data(file_path)
        suggestions = suggest_preprocessing(file_path)
        
        status = "✅ Data is ready for Cell2Sentence!" if validation['is_valid'] else "⚠️ Data needs preprocessing"
        
        # Format summary
        summary_lines = [
            f"**Data Summary:**",
            f"- Cells: {validation['summary']['n_cells']:,}",
            f"- Genes: {validation['summary']['n_genes']:,}",
            f"- Max Expression: {validation['summary']['max_expression']:.2f}",
            f"- Sparsity: {validation['summary']['sparsity']:.2%}",
            f"- Has Gene Names: {'✓' if validation['summary']['has_gene_names'] else '✗'}",
            f"- Has Cell Types: {'✓' if validation['summary']['has_cell_types'] else '✗'}",
            f"- Is Log Transformed: {'✓' if validation['summary']['is_log_transformed'] else '✗'}",
        ]
        
        if suggestions:
            summary_lines.append("\n**Suggested Preprocessing Steps:**")
            for sugg in suggestions:
                summary_lines.append(f"- {sugg}")
        
        return status, "\n".join(summary_lines)
        
    except Exception as e:
        return f"❌ Validation failed: {str(e)}", ""


def preprocess_file(
    file_path: str,
    min_genes: int,
    min_cells: int,
    normalize: bool
) -> Tuple[str, str, Optional[str]]:
    """
    Preprocess uploaded H5AD file
    
    Returns:
        Tuple of (status_message, stats_text, output_file_path)
    """
    if not file_path or not Path(file_path).exists():
        return "❌ No file uploaded", "", None
    
    try:
        # Create output file in temp directory
        output_path = Path(tempfile.gettempdir()) / "processed_data.h5ad"
        
        stats = auto_preprocess_data(
            file_path,
            str(output_path),
            min_genes=min_genes,
            min_cells=min_cells,
            normalize=normalize
        )
        
        stats_text = f"""**Preprocessing Complete!**
        
✅ Successfully processed data
        
**Statistics:**
- Cells: {stats['n_cells']:,}
- Genes: {stats['n_genes']:,}
- Filtered Cells: {stats['filtered_cells']:,}
- Filtered Genes: {stats['filtered_genes']:,}

📁 Processed file ready for prediction"""
        
        return "✅ Preprocessing successful!", stats_text, str(output_path)
        
    except Exception as e:
        return f"❌ Preprocessing failed: {str(e)}", "", None


def predict_cell_types(
    file_path: str,
    model_name: str,
    batch_size: int
) -> Tuple[str, pd.DataFrame, str]:
    """
    Predict cell types from preprocessed data
    
    Returns:
        Tuple of (status_message, predictions_dataframe, summary_text)
    """
    if not file_path or not Path(file_path).exists():
        return "❌ No file provided", pd.DataFrame(), ""
    
    try:
        predictions = quick_cell_type_prediction(
            file_path,
            model_name=model_name,
            batch_size=batch_size
        )
        
        # Create summary
        top_types = predictions['predicted_cell_type'].value_counts().head(10)
        summary_lines = [
            f"**Prediction Complete!**",
            f"\n✅ Predicted cell types for {len(predictions):,} cells",
            f"\n**Top 10 Predicted Cell Types:**"
        ]
        
        for cell_type, count in top_types.items():
            percentage = (count / len(predictions)) * 100
            summary_lines.append(f"- {cell_type}: {count:,} cells ({percentage:.1f}%)")
        
        return "✅ Prediction successful!", predictions, "\n".join(summary_lines)
        
    except Exception as e:
        return f"❌ Prediction failed: {str(e)}", pd.DataFrame(), ""


def create_gui():
    """Create and configure the Gradio interface"""
    
    # Custom CSS for better styling
    custom_css = """
    .gradio-container {
        font-family: 'Arial', sans-serif;
    }
    .title {
        text-align: center;
        color: #2563eb;
    }
    .step-header {
        background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
    }
    """
    
    with gr.Blocks(css=custom_css, title="Cell2Sentence Enhanced GUI") as app:
        
        # Header
        gr.Markdown(
            """
            # 🧬 Cell2Sentence Enhanced GUI
            ### Easy-to-use Single-cell Analysis with Large Language Models
            
            Welcome! This interface guides you through the Cell2Sentence workflow:
            1. **Validate** your data
            2. **Preprocess** if needed
            3. **Predict** cell types
            
            No coding required! 🎉
            """
        )
        
        # Version info
        gr.Markdown(f"*Version: {__version__}*")
        
        gr.Markdown("---")
        
        # Step 1: Data Validation
        gr.Markdown("## 📊 Step 1: Upload & Validate Data", elem_classes=["step-header"])
        gr.Markdown("Upload your single-cell data file (H5AD format) to check if it's ready for Cell2Sentence.")
        
        with gr.Row():
            with gr.Column():
                input_file = gr.File(
                    label="Upload H5AD File",
                    file_types=[".h5ad"],
                    type="filepath"
                )
                validate_btn = gr.Button("🔍 Validate Data", variant="primary")
            
            with gr.Column():
                validation_status = gr.Textbox(
                    label="Validation Status",
                    interactive=False
                )
                validation_details = gr.Markdown(label="Details")
        
        validate_btn.click(
            fn=validate_file,
            inputs=[input_file],
            outputs=[validation_status, validation_details]
        )
        
        gr.Markdown("---")
        
        # Step 2: Preprocessing
        gr.Markdown("## 🔄 Step 2: Preprocess Data", elem_classes=["step-header"])
        gr.Markdown("If your data needs preprocessing, configure and run preprocessing here.")
        
        with gr.Row():
            with gr.Column():
                preprocess_file_input = gr.File(
                    label="File to Preprocess (or use file from Step 1)",
                    file_types=[".h5ad"],
                    type="filepath"
                )
                
                with gr.Accordion("Preprocessing Options", open=True):
                    min_genes = gr.Slider(
                        minimum=50,
                        maximum=500,
                        value=200,
                        step=10,
                        label="Minimum Genes per Cell"
                    )
                    min_cells = gr.Slider(
                        minimum=1,
                        maximum=20,
                        value=3,
                        step=1,
                        label="Minimum Cells per Gene"
                    )
                    normalize_checkbox = gr.Checkbox(
                        value=True,
                        label="Apply Normalization (recommended)"
                    )
                
                preprocess_btn = gr.Button("🔄 Preprocess Data", variant="primary")
            
            with gr.Column():
                preprocess_status = gr.Textbox(
                    label="Preprocessing Status",
                    interactive=False
                )
                preprocess_stats = gr.Markdown(label="Statistics")
                processed_file_path = gr.Textbox(
                    label="Processed File Path",
                    visible=False
                )
        
        preprocess_btn.click(
            fn=preprocess_file,
            inputs=[preprocess_file_input, min_genes, min_cells, normalize_checkbox],
            outputs=[preprocess_status, preprocess_stats, processed_file_path]
        )
        
        gr.Markdown("---")
        
        # Step 3: Prediction
        gr.Markdown("## 🧠 Step 3: Predict Cell Types", elem_classes=["step-header"])
        gr.Markdown("Use a pretrained Cell2Sentence model to predict cell types.")
        
        with gr.Row():
            with gr.Column():
                prediction_file_input = gr.File(
                    label="Preprocessed File (or use processed file from Step 2)",
                    file_types=[".h5ad"],
                    type="filepath"
                )
                
                model_dropdown = gr.Dropdown(
                    choices=[
                        "vandijklab/C2S-Pythia-410m-cell-type-prediction",
                        "vandijklab/C2S-Pythia-410m-diverse-single-and-multi-cell-tasks",
                        "vandijklab/C2S-Scale-Pythia-1b-pt"
                    ],
                    value="vandijklab/C2S-Pythia-410m-cell-type-prediction",
                    label="Model Selection"
                )
                
                batch_size_slider = gr.Slider(
                    minimum=8,
                    maximum=128,
                    value=32,
                    step=8,
                    label="Batch Size"
                )
                
                predict_btn = gr.Button("🧠 Predict Cell Types", variant="primary")
            
            with gr.Column():
                prediction_status = gr.Textbox(
                    label="Prediction Status",
                    interactive=False
                )
                prediction_summary = gr.Markdown(label="Summary")
        
        with gr.Row():
            prediction_results = gr.DataFrame(
                label="Prediction Results",
                interactive=False
            )
        
        with gr.Row():
            download_results = gr.File(
                label="Download Results (CSV)",
                interactive=False
            )
        
        def predict_and_save(file_path, model_name, batch_size):
            """Predict and prepare file for download"""
            status, predictions_df, summary = predict_cell_types(
                file_path, model_name, batch_size
            )
            
            if not predictions_df.empty:
                # Save to temp file for download
                output_path = Path(tempfile.gettempdir()) / "c2s_predictions.csv"
                predictions_df.to_csv(output_path, index=False)
                return status, summary, predictions_df.head(100), str(output_path)
            else:
                return status, summary, predictions_df, None
        
        predict_btn.click(
            fn=predict_and_save,
            inputs=[prediction_file_input, model_dropdown, batch_size_slider],
            outputs=[prediction_status, prediction_summary, prediction_results, download_results]
        )
        
        # Auto-populate processed file to prediction input
        processed_file_path.change(
            fn=lambda x: x,
            inputs=[processed_file_path],
            outputs=[prediction_file_input]
        )
        
        # Auto-populate input file to preprocess input
        input_file.change(
            fn=lambda x: x,
            inputs=[input_file],
            outputs=[preprocess_file_input]
        )
        
        gr.Markdown("---")
        
        # Footer with help
        gr.Markdown(
            """
            ### 💡 Tips
            - **Supported Format**: H5AD (AnnData format) with raw or normalized counts
            - **Preprocessing**: Applies standard Scanpy preprocessing with log10 transformation
            - **Models**: Choose based on your task - cell type prediction is most common
            - **Results**: Download predictions as CSV for further analysis
            
            ### 📚 Resources
            - [GitHub Repository](https://github.com/mhendzel2/cell2sentence-enhanced)
            - [Original Cell2Sentence](https://github.com/vandijklab/cell2sentence)
            - [Documentation](https://vandijklab-cell2sentence.readthedocs.io/)
            
            ### 🆘 Need Help?
            If you encounter issues:
            1. Check that your file is in H5AD format
            2. Ensure gene names (not IDs) are in `adata.var_names`
            3. Try preprocessing if validation fails
            4. Use the CLI for more control: `c2s --help`
            """
        )
    
    return app


def launch_gui(
    share: bool = False,
    server_port: int = 7860,
    server_name: str = "127.0.0.1"
):
    """
    Launch the Cell2Sentence GUI
    
    Args:
        share: Create a public link (useful for remote access)
        server_port: Port to run the server on
        server_name: Server name/IP address
    """
    app = create_gui()
    
    print("🚀 Launching Cell2Sentence Enhanced GUI...")
    print(f"📡 Server will run on http://{server_name}:{server_port}")
    
    if share:
        print("🌐 Creating public link...")
    
    app.launch(
        share=share,
        server_port=server_port,
        server_name=server_name,
        show_error=True
    )


if __name__ == "__main__":
    launch_gui()
