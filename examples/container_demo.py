"""
Container and navigation controls demo of PyQt TDesign style library.
"""

import sys
import os

# Add the parent directory to the Python path so we can import pyqt_tdesign
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTabWidget, QToolBar, QMenuBar, QMenu, QAction, QDockWidget, QStackedWidget,
    QSplitter, QScrollArea, QGroupBox, QLabel, QFrame, QPushButton, QTextEdit
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon

# Import the PyQt TDesign style library
import pyqt_tdesign


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt TDesign Container and Navigation Demo")
        self.resize(1000, 800)
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create toolbar
        self.create_toolbar()
        
        # Create central widget with tabs
        self.create_central_widget()
        
        # Create dock widgets
        self.create_dock_widgets()
        
        # Set status bar
        self.statusBar().showMessage("Ready")
    
    def create_menu_bar(self):
        """Create the menu bar."""
        # File menu
        file_menu = self.menuBar().addMenu("&File")
        
        new_action = QAction("&New", self)
        new_action.setShortcut("Ctrl+N")
        file_menu.addAction(new_action)
        
        open_action = QAction("&Open", self)
        open_action.setShortcut("Ctrl+O")
        file_menu.addAction(open_action)
        
        save_action = QAction("&Save", self)
        save_action.setShortcut("Ctrl+S")
        file_menu.addAction(save_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit menu
        edit_menu = self.menuBar().addMenu("&Edit")
        
        undo_action = QAction("&Undo", self)
        undo_action.setShortcut("Ctrl+Z")
        edit_menu.addAction(undo_action)
        
        redo_action = QAction("&Redo", self)
        redo_action.setShortcut("Ctrl+Y")
        edit_menu.addAction(redo_action)
        
        edit_menu.addSeparator()
        
        cut_action = QAction("Cu&t", self)
        cut_action.setShortcut("Ctrl+X")
        edit_menu.addAction(cut_action)
        
        copy_action = QAction("&Copy", self)
        copy_action.setShortcut("Ctrl+C")
        edit_menu.addAction(copy_action)
        
        paste_action = QAction("&Paste", self)
        paste_action.setShortcut("Ctrl+V")
        edit_menu.addAction(paste_action)
        
        # View menu
        view_menu = self.menuBar().addMenu("&View")
        
        # Help menu
        help_menu = self.menuBar().addMenu("&Help")
        
        about_action = QAction("&About", self)
        help_menu.addAction(about_action)
    
    def create_toolbar(self):
        """Create the toolbar."""
        toolbar = self.addToolBar("Main Toolbar")
        toolbar.setMovable(True)
        toolbar.setFloatable(True)
        
        # Add actions to toolbar
        new_action = QAction("New", self)
        toolbar.addAction(new_action)
        
        open_action = QAction("Open", self)
        toolbar.addAction(open_action)
        
        save_action = QAction("Save", self)
        toolbar.addAction(save_action)
        
        toolbar.addSeparator()
        
        cut_action = QAction("Cut", self)
        toolbar.addAction(cut_action)
        
        copy_action = QAction("Copy", self)
        toolbar.addAction(copy_action)
        
        paste_action = QAction("Paste", self)
        toolbar.addAction(paste_action)
    
    def create_central_widget(self):
        """Create the central widget with tabs."""
        # Create tab widget
        tab_widget = QTabWidget()
        self.setCentralWidget(tab_widget)
        
        # Tab 1: Splitter demo
        splitter_tab = QWidget()
        splitter_layout = QVBoxLayout(splitter_tab)
        
        # Create a splitter
        splitter = QSplitter(Qt.Horizontal)
        
        # Left side: Text editor
        left_widget = QTextEdit()
        left_widget.setPlainText("This is a text editor on the left side of the splitter.")
        splitter.addWidget(left_widget)
        
        # Right side: Another splitter (vertical)
        right_splitter = QSplitter(Qt.Vertical)
        
        # Top right: Text editor
        top_right_widget = QTextEdit()
        top_right_widget.setPlainText("This is a text editor on the top right side.")
        right_splitter.addWidget(top_right_widget)
        
        # Bottom right: Text editor
        bottom_right_widget = QTextEdit()
        bottom_right_widget.setPlainText("This is a text editor on the bottom right side.")
        right_splitter.addWidget(bottom_right_widget)
        
        splitter.addWidget(right_splitter)
        
        # Set initial sizes
        splitter.setSizes([400, 600])
        right_splitter.setSizes([300, 300])
        
        splitter_layout.addWidget(splitter)
        
        tab_widget.addTab(splitter_tab, "Splitter Demo")
        
        # Tab 2: Scroll area demo
        scroll_tab = QWidget()
        scroll_layout = QVBoxLayout(scroll_tab)
        
        # Create a scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        
        # Create content for the scroll area
        scroll_content = QWidget()
        scroll_content_layout = QVBoxLayout(scroll_content)
        
        # Add a lot of content to make it scrollable
        for i in range(20):
            group = QGroupBox(f"Group {i+1}")
            group_layout = QVBoxLayout(group)
            
            label = QLabel(f"This is content for group {i+1}.")
            group_layout.addWidget(label)
            
            text_edit = QTextEdit()
            text_edit.setPlainText(f"Text editor for group {i+1}.")
            text_edit.setMaximumHeight(100)
            group_layout.addWidget(text_edit)
            
            scroll_content_layout.addWidget(group)
        
        scroll_area.setWidget(scroll_content)
        scroll_layout.addWidget(scroll_area)
        
        tab_widget.addTab(scroll_tab, "Scroll Area Demo")
        
        # Tab 3: Stacked widget demo
        stacked_tab = QWidget()
        stacked_layout = QVBoxLayout(stacked_tab)
        
        # Create a stacked widget
        stacked_widget = QStackedWidget()
        
        # Page 1
        page1 = QWidget()
        page1_layout = QVBoxLayout(page1)
        page1_layout.addWidget(QLabel("This is page 1 of the stacked widget."))
        page1_layout.addWidget(QTextEdit("Content for page 1."))
        stacked_widget.addWidget(page1)
        
        # Page 2
        page2 = QWidget()
        page2_layout = QVBoxLayout(page2)
        page2_layout.addWidget(QLabel("This is page 2 of the stacked widget."))
        page2_layout.addWidget(QTextEdit("Content for page 2."))
        stacked_widget.addWidget(page2)
        
        # Page 3
        page3 = QWidget()
        page3_layout = QVBoxLayout(page3)
        page3_layout.addWidget(QLabel("This is page 3 of the stacked widget."))
        page3_layout.addWidget(QTextEdit("Content for page 3."))
        stacked_widget.addWidget(page3)
        
        # Add navigation buttons
        button_layout = QHBoxLayout()
        
        prev_button = QPushButton("Previous Page")
        prev_button.clicked.connect(lambda: self.change_stacked_page(stacked_widget, -1))
        button_layout.addWidget(prev_button)
        
        next_button = QPushButton("Next Page")
        next_button.clicked.connect(lambda: self.change_stacked_page(stacked_widget, 1))
        button_layout.addWidget(next_button)
        
        stacked_layout.addWidget(stacked_widget)
        stacked_layout.addLayout(button_layout)
        
        tab_widget.addTab(stacked_tab, "Stacked Widget Demo")
        
        # Tab 4: Group box demo
        group_tab = QWidget()
        group_layout = QVBoxLayout(group_tab)
        
        # Create several group boxes
        basic_group = QGroupBox("Basic Information")
        basic_layout = QVBoxLayout(basic_group)
        basic_layout.addWidget(QLabel("This group box contains basic information."))
        basic_layout.addWidget(QTextEdit("Enter basic information here."))
        group_layout.addWidget(basic_group)
        
        advanced_group = QGroupBox("Advanced Settings")
        advanced_layout = QVBoxLayout(advanced_group)
        advanced_layout.addWidget(QLabel("This group box contains advanced settings."))
        advanced_layout.addWidget(QTextEdit("Enter advanced settings here."))
        group_layout.addWidget(advanced_group)
        
        tab_widget.addTab(group_tab, "Group Box Demo")
    
    def create_dock_widgets(self):
        """Create dock widgets."""
        # Left dock widget
        left_dock = QDockWidget("Left Panel", self)
        left_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        
        left_content = QWidget()
        left_layout = QVBoxLayout(left_content)
        left_layout.addWidget(QLabel("This is the left dock widget."))
        left_layout.addWidget(QTextEdit("Content for the left panel."))
        
        left_dock.setWidget(left_content)
        self.addDockWidget(Qt.LeftDockWidgetArea, left_dock)
        
        # Right dock widget
        right_dock = QDockWidget("Right Panel", self)
        right_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        
        right_content = QWidget()
        right_layout = QVBoxLayout(right_content)
        right_layout.addWidget(QLabel("This is the right dock widget."))
        right_layout.addWidget(QTextEdit("Content for the right panel."))
        
        right_dock.setWidget(right_content)
        self.addDockWidget(Qt.RightDockWidgetArea, right_dock)
        
        # Bottom dock widget
        bottom_dock = QDockWidget("Bottom Panel", self)
        bottom_dock.setAllowedAreas(Qt.BottomDockWidgetArea | Qt.TopDockWidgetArea)
        
        bottom_content = QWidget()
        bottom_layout = QVBoxLayout(bottom_content)
        bottom_layout.addWidget(QLabel("This is the bottom dock widget."))
        bottom_layout.addWidget(QTextEdit("Content for the bottom panel."))
        
        bottom_dock.setWidget(bottom_content)
        self.addDockWidget(Qt.BottomDockWidgetArea, bottom_dock)
    
    def change_stacked_page(self, stacked_widget, direction):
        """Change the current page of a stacked widget."""
        current_index = stacked_widget.currentIndex()
        new_index = current_index + direction
        
        # Wrap around if needed
        if new_index < 0:
            new_index = stacked_widget.count() - 1
        elif new_index >= stacked_widget.count():
            new_index = 0
        
        stacked_widget.setCurrentIndex(new_index)


def main():
    app = QApplication(sys.argv)
    
    # Apply TDesign style to the application
    pyqt_tdesign.apply_tdesign_style(app)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()