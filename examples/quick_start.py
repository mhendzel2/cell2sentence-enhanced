#!/usr/bin/env python3
"""
Cell2Sentence Enhanced - Quick Start Example

This script demonstrates the enhanced ease-of-use features of Cell2Sentence.
Run this after installing: pip install cell2sentence-enhanced[all]
"""

import cell2sentence as cs
import pandas as pd
from pathlib import Path

def main():
    print("🚀 Cell2Sentence Enhanced - Quick Start Example")
    print("=" * 50)
    
    # Example 1: Data Validation
    print("\n1️⃣ Data Validation Example")
    data_path = "example_data.h5ad"  # Replace with your data path
    
    if Path(data_path).exists():
        print(f"📊 Validating {data_path}...")
        try:
            validation = cs.validate_data(data_path)
            
            if validation['is_valid']:
                print("✅ Data is ready for Cell2Sentence!")
            else:
                print("⚠️ Data needs preprocessing")
                suggestions = cs.suggest_preprocessing(data_path)
                print("💡 Suggestions:")
                for suggestion in suggestions:
                    print(f"   • {suggestion}")
        except Exception as e:
            print(f"❌ Validation failed: {e}")
    else:
        print(f"📁 Data file not found: {data_path}")
        print("   Download sample data or replace with your file path")
    
    # Example 2: Auto-preprocessing (if data exists)
    print("\n2️⃣ Auto-preprocessing Example")
    if Path(data_path).exists():
        try:
            print(f"🔄 Auto-preprocessing {data_path}...")
            stats = cs.auto_preprocess_data(
                data_path,
                "processed_data.h5ad",
                min_genes=200,
                min_cells=3
            )
            print(f"✅ Processed {stats['n_cells']} cells and {stats['n_genes']} genes")
            print(f"📊 Filtered {stats['filtered_cells']} cells and {stats['filtered_genes']} genes")
        except Exception as e:
            print(f"❌ Preprocessing failed: {e}")
    else:
        print("📁 Skipping - no data file found")
    
    # Example 3: Quick Cell Type Prediction
    print("\n3️⃣ Quick Cell Type Prediction Example")
    processed_data = "processed_data.h5ad"
    if Path(processed_data).exists():
        try:
            print(f"🧠 Predicting cell types for {processed_data}...")
            predictions = cs.quick_cell_type_prediction(
                processed_data,
                model_name="vandijklab/C2S-Pythia-410m-cell-type-prediction"
            )
            print(f"✅ Predicted cell types for {len(predictions)} cells")
            print("\n📋 Top predicted cell types:")
            print(predictions['predicted_cell_type'].value_counts().head())
            
            # Save results
            predictions.to_csv("predictions.csv", index=False)
            print("💾 Saved predictions to predictions.csv")
            
        except Exception as e:
            print(f"❌ Prediction failed: {e}")
    else:
        print("📁 Skipping - no processed data found")
    
    # Example 4: Cell Generation
    print("\n4️⃣ Cell Generation Example")
    try:
        print("🧬 Generating synthetic T cells...")
        synthetic_cells = cs.generate_cells(
            cell_type="T cell",
            n_cells=5,
            model_name="vandijklab/C2S-Pythia-410m-cell-type-conditioned-cell-generation"
        )
        print(f"✅ Generated {len(synthetic_cells)} synthetic cells")
        print("\n📋 Generated cell sentences (first 2):")
        for i, sentence in enumerate(synthetic_cells['cell_sentence'].head(2)):
            print(f"   Cell {i+1}: {sentence[:100]}...")
            
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        print("   Note: This requires the cell generation model")
    
    # Example 5: Configuration-based Workflow
    print("\n5️⃣ Configuration Example")
    config_example = {
        'model': {
            'name': 'vandijklab/C2S-Pythia-410m-cell-type-prediction'
        },
        'data': {
            'input_path': data_path,
            'output_path': 'config_processed.h5ad'
        },
        'preprocessing': {
            'min_genes': 200,
            'min_cells': 3
        }
    }
    print("📋 Example configuration:")
    print(f"   Model: {config_example['model']['name']}")
    print(f"   Data: {config_example['data']['input_path']}")
    print(f"   Min genes: {config_example['preprocessing']['min_genes']}")
    
    print("\n🎉 Quick Start Example Complete!")
    print("=" * 50)
    print("Next steps:")
    print("1. Install: pip install cell2sentence-enhanced[all]")
    print("2. Try CLI: c2s quickstart --sample-data")
    print("3. Validate your data: c2s validate your_data.h5ad")
    print("4. Process: c2s preprocess your_data.h5ad")
    print("5. Predict: c2s predict your_processed_data.h5ad")

if __name__ == "__main__":
    main()