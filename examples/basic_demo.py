"""
Basic demo of PyQt TDesign style library.
"""

import sys
import os

# Add the parent directory to the Python path so we can import pyqt_tdesign
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QLabel, QGroupBox, QFrame, QTextEdit, QPlainTextEdit,
    QScrollArea
)
from PyQt5.QtCore import Qt

# Import the PyQt TDesign style library
import pyqt_tdesign


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt TDesign Demo")
        self.resize(900, 700)
        
        # Create a scroll area for the content
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        self.setCentralWidget(scroll_area)
        
        # Create central widget and layout
        central_widget = QWidget()
        scroll_area.setWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Add heading
        heading = QLabel("PyQt TDesign Style Demo")
        heading.setProperty("heading", True)
        main_layout.addWidget(heading)
        
        # Add description
        description = QLabel("This demo showcases the TDesign-styled PyQt widgets.")
        description.setProperty("text", "secondary")
        main_layout.addWidget(description)
        
        # Add horizontal line
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)
        
        # Create Typography section
        typography_group = QGroupBox("Typography")
        typography_layout = QVBoxLayout(typography_group)
        
        # Add headings
        typography_layout.addWidget(QLabel("Headings:"))
        
        heading_label1 = QLabel("Heading 1")
        heading_label1.setProperty("heading", True)
        typography_layout.addWidget(heading_label1)
        
        heading_label2 = QLabel("Heading 2")
        heading_label2.setProperty("subheading", True)
        typography_layout.addWidget(heading_label2)
        
        heading_label3 = QLabel("Heading 3")
        heading_label3.setProperty("caption", True)
        typography_layout.addWidget(heading_label3)
        
        # Add text styles
        typography_layout.addWidget(QLabel("Text Styles:"))
        
        body_text = QLabel("Body Text - Regular text for general content")
        typography_layout.addWidget(body_text)
        
        secondary_text = QLabel("Secondary Text - Less prominent text for supporting content")
        secondary_text.setProperty("text", "secondary")
        typography_layout.addWidget(secondary_text)
        
        placeholder_text = QLabel("Placeholder Text - Text used for placeholders")
        placeholder_text.setProperty("text", "placeholder")
        typography_layout.addWidget(placeholder_text)
        
        # Add status colors
        typography_layout.addWidget(QLabel("Status Colors:"))
        
        success_text = QLabel("Success Text")
        success_text.setProperty("status", "success")
        typography_layout.addWidget(success_text)
        
        warning_text = QLabel("Warning Text")
        warning_text.setProperty("status", "warning")
        typography_layout.addWidget(warning_text)
        
        error_text = QLabel("Error Text")
        error_text.setProperty("status", "error")
        typography_layout.addWidget(error_text)
        
        brand_text = QLabel("Brand Text")
        brand_text.setProperty("status", "brand")
        typography_layout.addWidget(brand_text)
        
        main_layout.addWidget(typography_group)
        
        # Create button group
        button_group = QGroupBox("Buttons")
        button_layout = QGridLayout(button_group)
        
        # Button types
        button_layout.addWidget(QLabel("Button Types:"), 0, 0)
        
        # Primary button
        primary_button = QPushButton("Primary Button")
        button_layout.addWidget(primary_button, 1, 0)
        
        # Secondary button
        secondary_button = QPushButton("Secondary Button")
        secondary_button.setFlat(True)
        button_layout.addWidget(secondary_button, 1, 1)
        
        # Text button
        text_button = QPushButton("Text Button")
        text_button.setProperty("text", True)
        button_layout.addWidget(text_button, 1, 2)
        
        # Button sizes
        button_layout.addWidget(QLabel("Button Sizes:"), 2, 0)
        
        # Small button
        small_button = QPushButton("Small Button")
        small_button.setProperty("size", "small")
        button_layout.addWidget(small_button, 3, 0)
        
        # Medium button (default)
        medium_button = QPushButton("Medium Button")
        button_layout.addWidget(medium_button, 3, 1)
        
        # Large button
        large_button = QPushButton("Large Button")
        large_button.setProperty("size", "large")
        button_layout.addWidget(large_button, 3, 2)
        
        # Button status
        button_layout.addWidget(QLabel("Button Status:"), 4, 0)
        
        # Success button
        success_button = QPushButton("Success Button")
        success_button.setProperty("type", "success")
        button_layout.addWidget(success_button, 5, 0)
        
        # Warning button
        warning_button = QPushButton("Warning Button")
        warning_button.setProperty("type", "warning")
        button_layout.addWidget(warning_button, 5, 1)
        
        # Danger button
        danger_button = QPushButton("Danger Button")
        danger_button.setProperty("type", "danger")
        button_layout.addWidget(danger_button, 5, 2)
        
        # Button shapes
        button_layout.addWidget(QLabel("Button Shapes:"), 6, 0)
        
        # Round button
        round_button = QPushButton("Round Button")
        round_button.setProperty("round", True)
        button_layout.addWidget(round_button, 7, 0)
        
        # Circle button
        circle_button = QPushButton("O")
        circle_button.setProperty("circle", True)
        button_layout.addWidget(circle_button, 7, 1)
        
        # Disabled button
        button_layout.addWidget(QLabel("Disabled Button:"), 8, 0)
        disabled_button = QPushButton("Disabled Button")
        disabled_button.setDisabled(True)
        button_layout.addWidget(disabled_button, 9, 0)
        
        main_layout.addWidget(button_group)
        
        # Create input group
        input_group = QGroupBox("Input Fields")
        input_layout = QGridLayout(input_group)
        
        # Input types
        input_layout.addWidget(QLabel("Input Types:"), 0, 0)
        
        # Normal input
        input_layout.addWidget(QLabel("Normal Input:"), 1, 0)
        normal_input = QLineEdit()
        normal_input.setPlaceholderText("Enter text here")
        input_layout.addWidget(normal_input, 1, 1)
        
        # Focused input
        input_layout.addWidget(QLabel("Focused Input:"), 2, 0)
        focused_input = QLineEdit()
        focused_input.setPlaceholderText("This input is focused")
        focused_input.setFocus()
        input_layout.addWidget(focused_input, 2, 1)
        
        # Input sizes
        input_layout.addWidget(QLabel("Input Sizes:"), 3, 0)
        
        # Small input
        input_layout.addWidget(QLabel("Small Input:"), 4, 0)
        small_input = QLineEdit()
        small_input.setPlaceholderText("Small input")
        small_input.setProperty("size", "small")
        input_layout.addWidget(small_input, 4, 1)
        
        # Medium input (default)
        input_layout.addWidget(QLabel("Medium Input:"), 5, 0)
        medium_input = QLineEdit()
        medium_input.setPlaceholderText("Medium input")
        input_layout.addWidget(medium_input, 5, 1)
        
        # Large input
        input_layout.addWidget(QLabel("Large Input:"), 6, 0)
        large_input = QLineEdit()
        large_input.setPlaceholderText("Large input")
        large_input.setProperty("size", "large")
        input_layout.addWidget(large_input, 6, 1)
        
        # Input status
        input_layout.addWidget(QLabel("Input Status:"), 7, 0)
        
        # Success input
        input_layout.addWidget(QLabel("Success Input:"), 8, 0)
        success_input = QLineEdit("Success input")
        success_input.setProperty("status", "success")
        input_layout.addWidget(success_input, 8, 1)
        
        # Warning input
        input_layout.addWidget(QLabel("Warning Input:"), 9, 0)
        warning_input = QLineEdit("Warning input")
        warning_input.setProperty("status", "warning")
        input_layout.addWidget(warning_input, 9, 1)
        
        # Error input
        input_layout.addWidget(QLabel("Error Input:"), 10, 0)
        error_input = QLineEdit("Error input")
        error_input.setProperty("status", "error")
        input_layout.addWidget(error_input, 10, 1)
        
        # Special states
        input_layout.addWidget(QLabel("Special States:"), 11, 0)
        
        # Disabled input
        input_layout.addWidget(QLabel("Disabled Input:"), 12, 0)
        disabled_input = QLineEdit("This input is disabled")
        disabled_input.setDisabled(True)
        input_layout.addWidget(disabled_input, 12, 1)
        
        # Read-only input
        input_layout.addWidget(QLabel("Read-only Input:"), 13, 0)
        readonly_input = QLineEdit("This input is read-only")
        readonly_input.setReadOnly(True)
        input_layout.addWidget(readonly_input, 13, 1)
        
        # Multi-line inputs
        input_layout.addWidget(QLabel("Multi-line Inputs:"), 14, 0)
        
        # Text edit
        input_layout.addWidget(QLabel("QTextEdit:"), 15, 0)
        text_edit = QTextEdit()
        text_edit.setPlaceholderText("Multi-line text editor with rich text support")
        text_edit.setMaximumHeight(100)
        input_layout.addWidget(text_edit, 15, 1)
        
        # Plain text edit
        input_layout.addWidget(QLabel("QPlainTextEdit:"), 16, 0)
        plain_text_edit = QPlainTextEdit()
        plain_text_edit.setPlaceholderText("Multi-line plain text editor")
        plain_text_edit.setMaximumHeight(100)
        input_layout.addWidget(plain_text_edit, 16, 1)
        
        main_layout.addWidget(input_group)
        
        # Add theme switcher
        theme_group = QGroupBox("Theme")
        theme_layout = QHBoxLayout(theme_group)
        
        light_theme_button = QPushButton("Light Theme")
        light_theme_button.clicked.connect(lambda: self.switch_theme("light"))
        theme_layout.addWidget(light_theme_button)
        
        dark_theme_button = QPushButton("Dark Theme")
        dark_theme_button.clicked.connect(lambda: self.switch_theme("dark"))
        theme_layout.addWidget(dark_theme_button)
        
        main_layout.addWidget(theme_group)
        
        # Add some spacing at the bottom
        main_layout.addStretch()
    
    def switch_theme(self, theme):
        """Switch between light and dark themes."""
        theme_manager = pyqt_tdesign.get_theme_manager()
        theme_manager.apply_theme(QApplication.instance(), theme)


def main():
    app = QApplication(sys.argv)
    
    # Apply TDesign style to the application
    pyqt_tdesign.apply_tdesign_style(app)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()