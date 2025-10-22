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
