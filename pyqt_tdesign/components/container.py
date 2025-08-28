"""
TDesign-styled container components for PyQt.
"""

from PyQt5.QtWidgets import (
    QTabWidget, QTabBar, QToolBar, QMenuBar, QMenu, QGroupBox,
    QFrame, QScrollArea, QSplitter
)
from PyQt5.QtCore import Qt, pyqtProperty


class TTabWidget(QTabWidget):
    """
    TDesign-styled tab widget.
    
    Attributes:
        variant: The tab widget variant ('card', 'line').
        size: The tab widget size ('small', 'medium', 'large').
    """
    
    def __init__(self, parent=None, variant="card", size="medium"):
        super().__init__(parent)
        self._variant = variant
        self._size = size
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant and size
        self.setProperty("variant", self._variant)
        self.setProperty("size", self._size)
        
        # Set tab position based on variant
        if self._variant == "card":
            self.setTabPosition(QTabWidget.North)
        
        # Set size based on the size property
        if self._size == "small":
            self.setStyleSheet("QTabBar::tab { height: 24px; }")
        elif self._size == "medium":
            self.setStyleSheet("QTabBar::tab { height: 32px; }")
        elif self._size == "large":
            self.setStyleSheet("QTabBar::tab { height: 40px; }")
    
    @pyqtProperty(str)
    def variant(self):
        """Get the tab widget variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the tab widget variant."""
        if value in ["card", "line"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Set tab position based on variant
            if value == "card":
                self.setTabPosition(QTabWidget.North)
            
            self.style().unpolish(self)
            self.style().polish(self)
    
    @pyqtProperty(str)
    def size(self):
        """Get the tab widget size."""
        return self._size
    
    @size.setter
    def size(self, value):
        """Set the tab widget size."""
        if value in ["small", "medium", "large"]:
            self._size = value
            self.setProperty("size", value)
            
            # Set size based on the size property
            if value == "small":
                self.setStyleSheet("QTabBar::tab { height: 24px; }")
            elif value == "medium":
                self.setStyleSheet("QTabBar::tab { height: 32px; }")
            elif value == "large":
                self.setStyleSheet("QTabBar::tab { height: 40px; }")
            
            self.style().unpolish(self)
            self.style().polish(self)


class TGroupBox(QGroupBox):
    """
    TDesign-styled group box.
    
    Attributes:
        variant: The group box variant ('default', 'card').
    """
    
    def __init__(self, title="", parent=None, variant="default"):
        super().__init__(title, parent)
        self._variant = variant
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant
        self.setProperty("variant", self._variant)
        
        # Set flat property based on variant
        if self._variant == "card":
            self.setFlat(False)
        else:
            self.setFlat(True)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the group box variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the group box variant."""
        if value in ["default", "card"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Set flat property based on variant
            if value == "card":
                self.setFlat(False)
            else:
                self.setFlat(True)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TFrame(QFrame):
    """
    TDesign-styled frame.
    
    Attributes:
        variant: The frame variant ('default', 'card', 'well').
    """
    
    def __init__(self, parent=None, variant="default"):
        super().__init__(parent)
        self._variant = variant
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant
        self.setProperty("variant", self._variant)
        
        # Set frame style based on variant
        if self._variant == "default":
            self.setFrameShape(QFrame.NoFrame)
        elif self._variant == "card":
            self.setFrameShape(QFrame.StyledPanel)
        elif self._variant == "well":
            self.setFrameShape(QFrame.StyledPanel)
            self.setProperty("well", True)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the frame variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the frame variant."""
        if value in ["default", "card", "well"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Reset properties
            self.setProperty("well", False)
            
            # Set frame style based on variant
            if value == "default":
                self.setFrameShape(QFrame.NoFrame)
            elif value == "card":
                self.setFrameShape(QFrame.StyledPanel)
            elif value == "well":
                self.setFrameShape(QFrame.StyledPanel)
                self.setProperty("well", True)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TScrollArea(QScrollArea):
    """
    TDesign-styled scroll area.
    
    Attributes:
        variant: The scroll area variant ('default', 'card').
    """
    
    def __init__(self, parent=None, variant="default"):
        super().__init__(parent)
        self._variant = variant
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant
        self.setProperty("variant", self._variant)
        
        # Set frame style based on variant
        if self._variant == "default":
            self.setFrameShape(QFrame.NoFrame)
        elif self._variant == "card":
            self.setFrameShape(QFrame.StyledPanel)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the scroll area variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the scroll area variant."""
        if value in ["default", "card"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Set frame style based on variant
            if value == "default":
                self.setFrameShape(QFrame.NoFrame)
            elif value == "card":
                self.setFrameShape(QFrame.StyledPanel)
            
            self.style().unpolish(self)
            self.style().polish(self)


class TSplitter(QSplitter):
    """
    TDesign-styled splitter.
    
    Attributes:
        variant: The splitter variant ('default', 'line').
    """
    
    def __init__(self, orientation=Qt.Horizontal, parent=None, variant="default"):
        super().__init__(orientation, parent)
        self._variant = variant
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        # Set properties based on variant
        self.setProperty("variant", self._variant)
        
        # Set handle width based on variant
        if self._variant == "default":
            self.setHandleWidth(5)
        elif self._variant == "line":
            self.setHandleWidth(1)
    
    @pyqtProperty(str)
    def variant(self):
        """Get the splitter variant."""
        return self._variant
    
    @variant.setter
    def variant(self, value):
        """Set the splitter variant."""
        if value in ["default", "line"]:
            self._variant = value
            self.setProperty("variant", value)
            
            # Set handle width based on variant
            if value == "default":
                self.setHandleWidth(5)
            elif value == "line":
                self.setHandleWidth(1)
            
            self.style().unpolish(self)
            self.style().polish(self)