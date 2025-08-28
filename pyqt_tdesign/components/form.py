"""
TDesign-styled form components for PyQt.
"""

from PyQt5.QtWidgets import (
    QCheckBox, QRadioButton, QComboBox, QSpinBox, QDoubleSpinBox,
    QSlider, QProgressBar
)
from PyQt5.QtCore import Qt, pyqtProperty


class TCheckBox(QCheckBox):
    """
    TDesign-styled checkbox.
    
    Attributes:
        size: The checkbox size ('small', 'medium', 'large').
    """
    
    def __init__(self, text="", parent=None, size="medium"):
        super().__init__(text, parent)
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on size
        self.setProperty("size", self._size)
    
    @pyqtProperty(str)
    def size(self):
        """Get the checkbox size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the checkbox size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            self.style().unpolish(self)
            self.style().polish(self)


class TRadioButton(QRadioButton):
    """
    TDesign-styled radio button.
    
    Attributes:
        size: The radio button size ('small', 'medium', 'large').
    """
    
    def __init__(self, text="", parent=None, size="medium"):
        super().__init__(text, parent)
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on size
        self.setProperty("size", self._size)
    
    @pyqtProperty(str)
    def size(self):
        """Get the radio button size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the radio button size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            self.style().unpolish(self)
            self.style().polish(self)


class TComboBox(QComboBox):
    """
    TDesign-styled combo box.
    
    Attributes:
        status: The input status ('default', 'success', 'warning', 'error').
        size: The combo box size ('small', 'medium', 'large').
    """
    
    def __init__(self, parent=None, status="default", size="medium"):
        super().__init__(parent)
        self._status = status
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on status and size
        self.setProperty("status", self._status)
        self.setProperty("size", self._size)
        
        # Set size based on the size property
        if self._size == "small":
            self.setMinimumHeight(24)
        elif self._size == "medium":
            self.setMinimumHeight(32)
        elif self._size == "large":
            self.setMinimumHeight(40)
    
    @pyqtProperty(str)
    def status(self):
        """Get the input status."""
        return self._status
    
    @status.setter
    def status(self, value):
        """Set the input status."""
        if value in ["default", "success", "warning", "error"]:
            self._status = value
            self.setProperty("status", value)
            self.style().unpolish(self)
            self.style().polish(self)
    
    @pyqtProperty(str)
    def size(self):
        """Get the combo box size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the combo box size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            
            # Set size based on the size property
            if value == "small":
                self.setMinimumHeight(24)
            elif value == "medium":
                self.setMinimumHeight(32)
            elif value == "large":
                self.setMinimumHeight(40)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TSpinBox(QSpinBox):
    """
    TDesign-styled spin box.
    
    Attributes:
        status: The input status ('default', 'success', 'warning', 'error').
        size: The spin box size ('small', 'medium', 'large').
    """
    
    def __init__(self, parent=None, status="default", size="medium"):
        super().__init__(parent)
        self._status = status
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on status and size
        self.setProperty("status", self._status)
        self.setProperty("size", self._size)
        
        # Set size based on the size property
        if self._size == "small":
            self.setMinimumHeight(24)
        elif self._size == "medium":
            self.setMinimumHeight(32)
        elif self._size == "large":
            self.setMinimumHeight(40)
    
    @pyqtProperty(str)
    def status(self):
        """Get the input status."""
        return self._status
    
    @status.setter
    def status(self, value):
        """Set the input status."""
        if value in ["default", "success", "warning", "error"]:
            self._status = value
            self.setProperty("status", value)
            self.style().unpolish(self)
            self.style().polish(self)
    
    @pyqtProperty(str)
    def size(self):
        """Get the spin box size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the spin box size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            
            # Set size based on the size property
            if value == "small":
                self.setMinimumHeight(24)
            elif value == "medium":
                self.setMinimumHeight(32)
            elif value == "large":
                self.setMinimumHeight(40)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TDoubleSpinBox(QDoubleSpinBox):
    """
    TDesign-styled double spin box.
    
    Attributes:
        status: The input status ('default', 'success', 'warning', 'error').
        size: The double spin box size ('small', 'medium', 'large').
    """
    
    def __init__(self, parent=None, status="default", size="medium"):
        super().__init__(parent)
        self._status = status
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on status and size
        self.setProperty("status", self._status)
        self.setProperty("size", self._size)
        
        # Set size based on the size property
        if self._size == "small":
            self.setMinimumHeight(24)
        elif self._size == "medium":
            self.setMinimumHeight(32)
        elif self._size == "large":
            self.setMinimumHeight(40)
    
    @pyqtProperty(str)
    def status(self):
        """Get the input status."""
        return self._status
    
    @status.setter
    def status(self, value):
        """Set the input status."""
        if value in ["default", "success", "warning", "error"]:
            self._status = value
            self.setProperty("status", value)
            self.style().unpolish(self)
            self.style().polish(self)
    
    @pyqtProperty(str)
    def size(self):
        """Get the double spin box size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the double spin box size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            
            # Set size based on the size property
            if value == "small":
                self.setMinimumHeight(24)
            elif value == "medium":
                self.setMinimumHeight(32)
            elif value == "large":
                self.setMinimumHeight(40)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TSlider(QSlider):
    """
    TDesign-styled slider.
    
    Attributes:
        size: The slider size ('small', 'medium', 'large').
    """
    
    def __init__(self, orientation=Qt.Horizontal, parent=None, size="medium"):
        super().__init__(orientation, parent)
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on size
        self.setProperty("size", self._size)
    
    @pyqtProperty(str)
    def size(self):
        """Get the slider size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the slider size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            self.style().unpolish(self)
            self.style().polish(self)


class TProgressBar(QProgressBar):
    """
    TDesign-styled progress bar.
    
    Attributes:
        size: The progress bar size ('small', 'medium', 'large').
        variant: The progress bar variant ('line', 'circle').
    """
    
    def __init__(self, parent=None, size="medium", variant="line"):
        super().__init__(parent)
        self._size = size
        self._variant = variant
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on size and variant
        self.setProperty("size", self._size)
        self.setProperty("variant", self._variant)
        
        # Set size based on the size property
        if self._size == "small":
            self.setFixedHeight(4 if self._variant == "line" else 24)
        elif self._size == "medium":
            self.setFixedHeight(8 if self._variant == "line" else 32)
        elif self._size == "large":
            self.setFixedHeight(12 if self._variant == "line" else 40)
    
    @pyqtProperty(str)
    def size(self):
        """Get the progress bar size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the progress bar size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            
            # Set size based on the size property
            if value == "small":
                self.setFixedHeight(4 if self._variant == "line" else 24)
            elif value == "medium":
                self.setFixedHeight(8 if self._variant == "line" else 32)
            elif value == "large":
                self.setFixedHeight(12 if self._variant == "line" else 40)
            
            self.style().unpolish(self)
            self.style().polish(self)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the progress bar variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the progress bar variant."""
        if value in ["line", "circle"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Set size based on the size property
            if self._size == "small":
                self.setFixedHeight(4 if value == "line" else 24)
            elif self._size == "medium":
                self.setFixedHeight(8 if value == "line" else 32)
            elif self._size == "large":
                self.setFixedHeight(12 if value == "line" else 40)
            
            self.style().unpolish(self)
            self.style().polish(self)