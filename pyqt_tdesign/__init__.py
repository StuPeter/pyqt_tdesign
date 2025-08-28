"""
PyQt TDesign - A TDesign style library for PyQt.
"""

__version__ = '0.1.0'

# Import public API
from .style_manager import apply_tdesign_style, get_theme_manager

# Import components
from .components import (
    # Basic components
    TButton, TLabel, TLineEdit, TTextEdit, TPlainTextEdit,
    
    # Form components
    TCheckBox, TRadioButton, TComboBox, TSpinBox, TDoubleSpinBox,
    TSlider, TProgressBar,
    
    # Container components
    TTabWidget, TGroupBox, TFrame, TScrollArea, TSplitter
)

__all__ = [
    # Style manager
    'apply_tdesign_style', 'get_theme_manager',
    
    # Basic components
    'TButton', 'TLabel', 'TLineEdit', 'TTextEdit', 'TPlainTextEdit',
    
    # Form components
    'TCheckBox', 'TRadioButton', 'TComboBox', 'TSpinBox', 'TDoubleSpinBox',
    'TSlider', 'TProgressBar',
    
    # Container components
    'TTabWidget', 'TGroupBox', 'TFrame', 'TScrollArea', 'TSplitter'
]