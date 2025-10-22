"""
Command Line Interface for Cell2Sentence Enhanced
"""

import typer
import yaml
from pathlib import Path
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
import os

app = typer.Typer(
    name="cell2sentence",
    help="Cell2Sentence Enhanced: Easy-to-use Single-cell Analysis With LLMs",
    add_completion=False
)
console = Console()

@app.command()
def quickstart(
    sample_data: bool = typer.Option(True, "--sample-data/--no-sample-data", help="Download sample data"),
    output_dir: str = typer.Option("./c2s_quickstart", help="Output directory for quickstart")
):
    """
    Quick start setup with sample data and configuration
    """
    console.print("🚀 [bold blue]Cell2Sentence Enhanced Quickstart[/bold blue]")
    
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    # Create sample config
    config = {
        "model": {
            "name": "vandijklab/C2S-Pythia-410m-cell-type-prediction",
            "cache_dir": "./models"
        },
        "data": {
            "input_path": "data/raw_counts.h5ad",
            "output_path": "data/processed.h5ad"
        },
        "preprocessing": {
            "min_genes": 200,
            "min_cells": 3,
            "normalize_method": "log10"
        },
        "tasks": ["cell_type_prediction"]
    }
    
    config_path = output_path / "c2s_config.yaml"
    with open(config_path, 'w') as f:
        yaml.dump(config, f, default_flow_style=False)
    
    console.print(f"✅ Created configuration file: {config_path}")
    
    if sample_data:
        console.print("📥 Sample data would be downloaded here (placeholder)")
        # TODO: Implement sample data download
    
    console.print(f"🎉 Quickstart setup complete in {output_dir}")
    console.print("Next steps:")
    console.print("1. Edit c2s_config.yaml with your data paths")
    console.print("2. Run: c2s preprocess --config c2s_config.yaml")
    console.print("3. Run: c2s predict --config c2s_config.yaml")

@app.command()
def preprocess(
    input_file: str = typer.Argument(..., help="Input H5AD file path"),
    output_file: str = typer.Option(None, help="Output H5AD file path"),
    config: str = typer.Option(None, help="Configuration YAML file"),
    min_genes: int = typer.Option(200, help="Minimum genes per cell"),
    min_cells: int = typer.Option(3, help="Minimum cells per gene"),
    normalize: bool = typer.Option(True, help="Apply normalization")
):
    """
    Preprocess single-cell data for Cell2Sentence
    """
    console.print("🔄 [bold blue]Preprocessing single-cell data...[/bold blue]")
    
    if not Path(input_file).exists():
        console.print(f"❌ [red]Input file not found: {input_file}[/red]")
        raise typer.Exit(1)
    
    # Load configuration if provided
    if config and Path(config).exists():
        with open(config, 'r') as f:
            config_data = yaml.safe_load(f)
            min_genes = config_data.get('preprocessing', {}).get('min_genes', min_genes)
            min_cells = config_data.get('preprocessing', {}).get('min_cells', min_cells)
    
    if output_file is None:
        output_file = input_file.replace('.h5ad', '_preprocessed.h5ad')
    
    # Import here to avoid loading heavy dependencies unless needed
    try:
        from .workflows import auto_preprocess_data
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Processing data...", total=None)
            result = auto_preprocess_data(
                input_file, 
                output_file, 
                min_genes=min_genes, 
                min_cells=min_cells,
                normalize=normalize
            )
            progress.update(task, completed=True)
        
        console.print(f"✅ [green]Preprocessing complete: {output_file}[/green]")
        console.print(f"📊 Processed {result['n_cells']} cells and {result['n_genes']} genes")
        
    except ImportError as e:
        console.print(f"❌ [red]Error importing required modules: {e}[/red]")
        console.print("Please ensure all dependencies are installed: pip install cell2sentence[all]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"❌ [red]Preprocessing failed: {e}[/red]")
        raise typer.Exit(1)

@app.command()
def predict(
    input_file: str = typer.Argument(..., help="Input preprocessed H5AD file"),
    model_name: str = typer.Option("vandijklab/C2S-Pythia-410m-cell-type-prediction", help="Model name or path"),
    output_file: str = typer.Option(None, help="Output file for predictions"),
    config: str = typer.Option(None, help="Configuration YAML file"),
    batch_size: int = typer.Option(32, help="Batch size for prediction")
):
    """
    Predict cell types using Cell2Sentence model
    """
    console.print("🧠 [bold blue]Running cell type prediction...[/bold blue]")
    
    if not Path(input_file).exists():
        console.print(f"❌ [red]Input file not found: {input_file}[/red]")
        raise typer.Exit(1)
    
    # Load configuration if provided
    if config and Path(config).exists():
        with open(config, 'r') as f:
            config_data = yaml.safe_load(f)
            model_name = config_data.get('model', {}).get('name', model_name)
    
    if output_file is None:
        output_file = input_file.replace('.h5ad', '_predictions.csv')
    
    try:
        from .workflows import quick_cell_type_prediction
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Loading model and predicting...", total=None)
            predictions = quick_cell_type_prediction(
                input_file, 
                model_name=model_name,
                batch_size=batch_size
            )
            progress.update(task, completed=True)
        
        # Save predictions
        predictions.to_csv(output_file, index=False)
        console.print(f"✅ [green]Predictions saved to: {output_file}[/green]")
        
        # Show summary
        table = Table(title="Prediction Summary")
        table.add_column("Cell Type", style="cyan")
        table.add_column("Count", style="green")
        
        for cell_type, count in predictions['predicted_cell_type'].value_counts().head(10).items():
            table.add_row(str(cell_type), str(count))
        
        console.print(table)
        
    except Exception as e:
        console.print(f"❌ [red]Prediction failed: {e}[/red]")
        raise typer.Exit(1)

@app.command()
def models():
    """
    List available Cell2Sentence models
    """
    console.print("📋 [bold blue]Available Cell2Sentence Models[/bold blue]")
    
    models_info = [
        {
            "name": "C2S-Pythia-410m-cell-type-prediction", 
            "task": "Cell Type Prediction",
            "size": "410M"
        },
        {
            "name": "C2S-Pythia-410m-cell-type-conditioned-cell-generation",
            "task": "Cell Generation", 
            "size": "410M"
        },
        {
            "name": "C2S-Pythia-410m-diverse-single-and-multi-cell-tasks",
            "task": "Multi-task",
            "size": "410M"
        },
        {
            "name": "C2S-Scale-Pythia-1b-pt",
            "task": "Foundation Model",
            "size": "1B"
        }
    ]
    
    table = Table()
    table.add_column("Model Name", style="cyan")
    table.add_column("Task", style="green")
    table.add_column("Size", style="yellow")
    
    for model in models_info:
        table.add_row(model["name"], model["task"], model["size"])
    
    console.print(table)

@app.command()
def validate(
    input_file: str = typer.Argument(..., help="Input H5AD file to validate")
):
    """
    Validate data format and suggest preprocessing steps
    """
    console.print("🔍 [bold blue]Validating data format...[/bold blue]")
    
    if not Path(input_file).exists():
        console.print(f"❌ [red]File not found: {input_file}[/red]")
        raise typer.Exit(1)
    
    try:
        from .workflows import validate_data, suggest_preprocessing
        
        validation_result = validate_data(input_file)
        suggestions = suggest_preprocessing(input_file)
        
        # Display results
        if validation_result['is_valid']:
            console.print("✅ [green]Data is ready for Cell2Sentence![/green]")
        else:
            console.print("⚠️ [yellow]Data needs preprocessing[/yellow]")
            
        console.print("\n📊 [bold]Data Summary:[/bold]")
        for key, value in validation_result['summary'].items():
            console.print(f"  {key}: {value}")
        
        if suggestions:
            console.print("\n💡 [bold]Suggested preprocessing steps:[/bold]")
            for suggestion in suggestions:
                console.print(f"  • {suggestion}")
                
    except Exception as e:
        console.print(f"❌ [red]Validation failed: {e}[/red]")
        raise typer.Exit(1)

@app.command()
def version():
    """
    Show version information
    """
    from . import __version__
    console.print(f"Cell2Sentence Enhanced v{__version__}")

@app.command()
def gui(
    share: bool = typer.Option(False, "--share", help="Create a public link for sharing"),
    port: int = typer.Option(7860, "--port", help="Port to run the server on"),
    host: str = typer.Option("127.0.0.1", "--host", help="Host address to bind to")
):
    """
    Launch the Cell2Sentence web-based GUI
    """
    console.print("🎨 [bold blue]Launching Cell2Sentence Enhanced GUI...[/bold blue]")
    
    try:
        from .gui import launch_gui
        
        if share:
            console.print("🌐 [yellow]Creating public link for sharing...[/yellow]")
        
        console.print(f"📡 Server will run on http://{host}:{port}")
        console.print("💡 Press Ctrl+C to stop the server")
        
        launch_gui(share=share, server_port=port, server_name=host)
        
    except ImportError as e:
        console.print(f"❌ [red]GUI dependencies not installed: {e}[/red]")
        console.print("Install GUI dependencies with: pip install cell2sentence-enhanced[gui]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"❌ [red]Failed to launch GUI: {e}[/red]")
        raise typer.Exit(1)

def main():
    """Main entry point for CLI"""
    app()

if __name__ == "__main__":
    main()