"""
Quick test script for Cell2Sentence Enhanced installation
"""

import sys

def test_imports():
    """Test if all modules can be imported"""
    print("=" * 60)
    print("Testing Cell2Sentence Enhanced Installation")
    print("=" * 60)
    
    print("\n1. Testing core imports...")
    try:
        import cell2sentence as cs
        print(f"   ✓ cell2sentence version: {cs.__version__}")
    except Exception as e:
        print(f"   ✗ Failed to import cell2sentence: {e}")
        return False
    
    print("\n2. Testing core modules...")
    try:
        from cell2sentence import CSData, CSModel
        print("   ✓ CSData and CSModel imported")
    except Exception as e:
        print(f"   ✗ Failed to import core modules: {e}")
    
    print("\n3. Testing high-level workflows...")
    try:
        from cell2sentence import (
            auto_preprocess_data,
            quick_cell_type_prediction,
            validate_data,
            suggest_preprocessing
        )
        print("   ✓ Workflow functions imported")
    except Exception as e:
        print(f"   ✗ Failed to import workflows: {e}")
    
    print("\n4. Testing CLI availability...")
    try:
        import cell2sentence.cli as cli
        print("   ✓ CLI module imported")
    except Exception as e:
        print(f"   ✗ Failed to import CLI: {e}")
    
    print("\n5. Testing GUI module...")
    try:
        import cell2sentence.gui as gui
        print("   ✓ GUI module imported (gradio available)")
    except Exception as e:
        print(f"   ⚠ GUI module not available: {e}")
        print("     Install with: pip install cell2sentence-enhanced[gui]")
    
    print("\n6. Checking launch_gui function...")
    try:
        func = cs.launch_gui
        print(f"   ✓ launch_gui function available: {func}")
    except Exception as e:
        print(f"   ⚠ launch_gui not available: {e}")
    
    print("\n7. Testing dependencies...")
    deps = {
        'torch': 'PyTorch',
        'transformers': 'Hugging Face Transformers',
        'anndata': 'AnnData',
        'scanpy': 'Scanpy',
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'typer': 'Typer CLI',
        'rich': 'Rich terminal',
        'pyyaml': 'PyYAML',
    }
    
    for module, name in deps.items():
        try:
            __import__(module)
            print(f"   ✓ {name}")
        except ImportError:
            print(f"   ✗ {name} not found")
    
    print("\n" + "=" * 60)
    print("Installation test complete!")
    print("=" * 60)
    
    return True

def test_cli_commands():
    """Test CLI command availability"""
    print("\n" + "=" * 60)
    print("Testing CLI Commands")
    print("=" * 60)
    
    import subprocess
    
    commands_to_test = [
        "c2s --help",
        "c2s version",
    ]
    
    for cmd in commands_to_test:
        print(f"\nTesting: {cmd}")
        try:
            result = subprocess.run(
                cmd.split(),
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                print("   ✓ Command works")
                print(f"     Output: {result.stdout[:100]}")
            else:
                print(f"   ✗ Command failed with code {result.returncode}")
        except FileNotFoundError:
            print("   ⚠ Command 'c2s' not found in PATH")
            print("     Try: python -m cell2sentence.cli --help")
        except Exception as e:
            print(f"   ✗ Error: {e}")

def test_simple_workflow():
    """Test if we can load test data"""
    print("\n" + "=" * 60)
    print("Testing Simple Workflow Functions")
    print("=" * 60)
    
    print("\n1. Testing test data loading...")
    try:
        test_file = "src/cell2sentence/tests/immune_tissue_10cells.h5ad"
        import os
        if os.path.exists(test_file):
            print(f"   ✓ Test file found: {test_file}")
            
            print("\n2. Testing validate_data...")
            try:
                import cell2sentence as cs
                validation = cs.validate_data(test_file)
                print(f"   ✓ Validation completed")
                print(f"     Valid: {validation['is_valid']}")
                print(f"     Cells: {validation['summary']['n_cells']}")
                print(f"     Genes: {validation['summary']['n_genes']}")
            except Exception as e:
                print(f"   ✗ Validation failed: {e}")
        else:
            print(f"   ⚠ Test file not found: {test_file}")
    except Exception as e:
        print(f"   ✗ Error: {e}")

if __name__ == "__main__":
    print("Python version:", sys.version)
    print("Python executable:", sys.executable)
    print()
    
    # Run tests
    test_imports()
    test_cli_commands()
    test_simple_workflow()
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)
