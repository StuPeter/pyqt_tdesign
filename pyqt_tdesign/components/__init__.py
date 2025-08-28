"""
TDesign-styled components for PyQt.
"""

from .basic import (
    TButton, TLabel, TLineEdit, TTextEdit, TPlainTextEdit
)
from .form import (
    TCheckBox, TRadioButton, TComboBox, TSpinBox, TDoubleSpinBox,
    TSlider, TProgressBar
)
from .container import (
    TTabWidget, TGroupBox, TFrame, TScrollArea, TSplitter
)

__all__ = [
    # Basic components
    'TButton', 'TLabel', 'TLineEdit', 'TTextEdit', 'TPlainTextEdit',
    
    # Form components
    'TCheckBox', 'TRadioButton', 'TComboBox', 'TSpinBox', 'TDoubleSpinBox',
    'TSlider', 'TProgressBar',
    
    # Container components
    'TTabWidget', 'TGroupBox', 'TFrame', 'TScrollArea', 'TSplitter'
]