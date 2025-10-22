"""cell2sentence enhanced"""
__version__ = "2.0.0"

from .csdata import CSData
from .csmodel import CSModel
from . import tasks
from . import workflows

# Make common functions easily accessible
from .workflows import (
    auto_preprocess_data,
    quick_cell_type_prediction,
    validate_data,
    suggest_preprocessing,
    quick_start_tutorial,
    embed_cells,
    generate_cells
)

# GUI launcher (optional, requires gradio)
def launch_gui(**kwargs):
    """Launch the Cell2Sentence GUI (requires gradio)"""
    try:
        from .gui import launch_gui as _launch_gui
        return _launch_gui(**kwargs)
    except ImportError:
        raise ImportError(
            "GUI dependencies not installed. "
            "Install with: pip install cell2sentence-enhanced[gui]"
        )
