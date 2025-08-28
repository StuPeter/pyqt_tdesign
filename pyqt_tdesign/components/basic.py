"""
TDesign-styled basic components for PyQt.
"""

from PyQt5.QtWidgets import (
    QPushButton, QLabel, QLineEdit, QTextEdit, QPlainTextEdit
)
from PyQt5.QtCore import Qt, pyqtProperty, QSize
from PyQt5.QtGui import QColor, QPalette


class TButton(QPushButton):
    """
    TDesign-styled button.
    
    Attributes:
        variant: The button variant ('primary', 'secondary', 'text', 'outline').
        size: The button size ('small', 'medium', 'large').
    """
    
    def __init__(self, text="", parent=None, variant="primary", size="medium"):
        super().__init__(text, parent)
        self._variant = variant
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant and size
        self.setProperty("variant", self._variant)
        self.setProperty("size", self._size)
        
        # Set size based on the size property
        if self._size == "small":
            self.setMinimumHeight(24)
        elif self._size == "medium":
            self.setMinimumHeight(32)
        elif self._size == "large":
            self.setMinimumHeight(40)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the button variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the button variant."""
        if value in ["primary", "secondary", "text", "outline"]:
            self._variant = value
            self.setProperty("variant", value)
            self.style().unpolish(self)
            self.style().polish(self)
    
    @pyqtProperty(str)
    def size(self):
        """Get the button size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the button size."""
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


class TLabel(QLabel):
    """
    TDesign-styled label.
    
    Attributes:
        variant: The label variant ('title', 'subtitle', 'body', 'caption').
    """
    
    def __init__(self, text="", parent=None, variant="body"):
        super().__init__(text, parent)
        self._variant = variant
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant
        self.setProperty("variant", self._variant)
        
        # Set font size based on the variant
        if self._variant == "title":
            self.setProperty("heading", True)
        elif self._variant == "subtitle":
            self.setProperty("subheading", True)
        elif self._variant == "caption":
            self.setProperty("caption", True)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the label variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the label variant."""
        if value in ["title", "subtitle", "body", "caption"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Reset all properties
            self.setProperty("heading", False)
            self.setProperty("subheading", False)
            self.setProperty("caption", False)
            
            # Set font size based on the variant
            if value == "title":
                self.setProperty("heading", True)
            elif value == "subtitle":
                self.setProperty("subheading", True)
            elif value == "caption":
                self.setProperty("caption", True)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TLineEdit(QLineEdit):
    """
    TDesign-styled line edit.
    
    Attributes:
        status: The input status ('default', 'success', 'warning', 'error').
        size: The input size ('small', 'medium', 'large').
    """
    
    def __init__(self, text="", parent=None, status="default", size="medium"):
        super().__init__(text, parent)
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
        """Get the input size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the input size."""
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


class TTextEdit(QTextEdit):
    """
    TDesign-styled text edit.
    
    Attributes:
        status: The input status ('default', 'success', 'warning', 'error').
    """
    
    def __init__(self, text="", parent=None, status="default"):
        super().__init__(parent)
        if text:
            self.setText(text)
        self._status = status
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on status
        self.setProperty("status", self._status)
    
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


class TPlainTextEdit(QPlainTextEdit):
    """
    TDesign-styled plain text edit.
    
    Attributes:
        status: The input status ('default', 'success', 'warning', 'error').
    """
    
    def __init__(self, text="", parent=None, status="default"):
        super().__init__(parent)
        if text:
            self.setPlainText(text)
        self._status = status
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on status
        self.setProperty("status", self._status)
    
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