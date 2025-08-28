"""
Theme switching demo for PyQt TDesign style library.
"""

import sys
import os
import json

# Add the parent directory to the Python path so we can import pyqt_tdesign
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit, QComboBox, QCheckBox, QRadioButton,
    QSlider, QSpinBox, QDoubleSpinBox, QGroupBox, QTabWidget, QColorDialog,
    QFileDialog, QMessageBox, QScrollArea
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QColor

# Import the PyQt TDesign style library
import pyqt_tdesign
from pyqt_tdesign.style_manager import get_theme_manager


class ColorPicker(QWidget):
    """
    A simple color picker widget.
    """
    
    def __init__(self, label_text, initial_color, parent=None):
        super().__init__(parent)
        self.color = QColor(initial_color)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.label = QLabel(label_text)
        layout.addWidget(self.label)
        
        self.color_preview = QWidget()
        self.color_preview.setFixedSize(24, 24)
        self.color_preview.setStyleSheet(f"background-color: {initial_color}; border: 1px solid #dcdcdc;")
        layout.addWidget(self.color_preview)
        
        self.pick_button = QPushButton("Pick")
        self.pick_button.clicked.connect(self.pick_color)
        layout.addWidget(self.pick_button)
    
    def pick_color(self):
        """Open a color dialog to pick a color."""
        color = QColorDialog.getColor(self.color, self, "Pick a color")
        if color.isValid():
            self.color = color
            self.color_preview.setStyleSheet(f"background-color: {color.name()}; border: 1px solid #dcdcdc;")
    
    def get_color(self):
        """Get the selected color."""
        return self.color.name()


class ThemeEditorWidget(QWidget):
    """
    Widget for editing theme variables.
    """
    
    def __init__(self, theme_manager, parent=None):
        super().__init__(parent)
        self.theme_manager = theme_manager
        self.current_theme = theme_manager.get_current_theme()
        self.theme_vars = theme_manager.get_theme_variables(self.current_theme).copy()
        
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)
        
        # Theme selection
        theme_layout = QHBoxLayout()
        theme_layout.addWidget(QLabel("Current Theme:"))
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(self.theme_manager.get_available_themes())
        self.theme_combo.setCurrentText(self.current_theme)
        self.theme_combo.currentTextChanged.connect(self.on_theme_changed)
        theme_layout.addWidget(self.theme_combo)
        
        layout.addLayout(theme_layout)
        
        # Theme variables
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        
        # Brand colors
        brand_group = QGroupBox("Brand Colors")
        brand_layout = QVBoxLayout(brand_group)
        
        self.brand_color = ColorPicker("Brand Color:", self.theme_vars["brand-color"], self)
        brand_layout.addWidget(self.brand_color)
        
        self.brand_color_hover = ColorPicker("Brand Hover:", self.theme_vars["brand-color-hover"], self)
        brand_layout.addWidget(self.brand_color_hover)
        
        self.brand_color_active = ColorPicker("Brand Active:", self.theme_vars["brand-color-active"], self)
        brand_layout.addWidget(self.brand_color_active)
        
        self.brand_color_focus = ColorPicker("Brand Focus:", self.theme_vars["brand-color-focus"], self)
        brand_layout.addWidget(self.brand_color_focus)
        
        self.brand_color_light = ColorPicker("Brand Light:", self.theme_vars["brand-color-light"], self)
        brand_layout.addWidget(self.brand_color_light)
        
        scroll_layout.addWidget(brand_group)
        
        # Text colors
        text_group = QGroupBox("Text Colors")
        text_layout = QVBoxLayout(text_group)
        
        self.text_color_primary = ColorPicker("Text Primary:", self.theme_vars["text-color-primary"], self)
        text_layout.addWidget(self.text_color_primary)
        
        self.text_color_secondary = ColorPicker("Text Secondary:", self.theme_vars["text-color-secondary"], self)
        text_layout.addWidget(self.text_color_secondary)
        
        self.text_color_placeholder = ColorPicker("Text Placeholder:", self.theme_vars["text-color-placeholder"], self)
        text_layout.addWidget(self.text_color_placeholder)
        
        self.text_color_disabled = ColorPicker("Text Disabled:", self.theme_vars["text-color-disabled"], self)
        text_layout.addWidget(self.text_color_disabled)
        
        self.text_color_anti = ColorPicker("Text Anti:", self.theme_vars["text-color-anti"], self)
        text_layout.addWidget(self.text_color_anti)
        
        scroll_layout.addWidget(text_group)
        
        # Background colors
        bg_group = QGroupBox("Background Colors")
        bg_layout = QVBoxLayout(bg_group)
        
        self.bg_color_page = ColorPicker("Page Background:", self.theme_vars["bg-color-page"], self)
        bg_layout.addWidget(self.bg_color_page)
        
        self.bg_color_container = ColorPicker("Container Background:", self.theme_vars["bg-color-container"], self)
        bg_layout.addWidget(self.bg_color_container)
        
        self.bg_color_component = ColorPicker("Component Background:", self.theme_vars["bg-color-component"], self)
        bg_layout.addWidget(self.bg_color_component)
        
        self.bg_color_component_hover = ColorPicker("Component Hover:", self.theme_vars["bg-color-component-hover"], self)
        bg_layout.addWidget(self.bg_color_component_hover)
        
        self.bg_color_component_active = ColorPicker("Component Active:", self.theme_vars["bg-color-component-active"], self)
        bg_layout.addWidget(self.bg_color_component_active)
        
        self.bg_color_component_disabled = ColorPicker("Component Disabled:", self.theme_vars["bg-color-component-disabled"], self)
        bg_layout.addWidget(self.bg_color_component_disabled)
        
        scroll_layout.addWidget(bg_group)
        
        # Border colors
        border_group = QGroupBox("Border Colors")
        border_layout = QVBoxLayout(border_group)
        
        self.border_level_1_color = ColorPicker("Border Level 1:", self.theme_vars["border-level-1-color"], self)
        border_layout.addWidget(self.border_level_1_color)
        
        self.border_level_2_color = ColorPicker("Border Level 2:", self.theme_vars["border-level-2-color"], self)
        border_layout.addWidget(self.border_level_2_color)
        
        scroll_layout.addWidget(border_group)
        
        # Function colors
        function_group = QGroupBox("Function Colors")
        function_layout = QVBoxLayout(function_group)
        
        self.error_color = ColorPicker("Error:", self.theme_vars["error-color"], self)
        function_layout.addWidget(self.error_color)
        
        self.warning_color = ColorPicker("Warning:", self.theme_vars["warning-color"], self)
        function_layout.addWidget(self.warning_color)
        
        self.success_color = ColorPicker("Success:", self.theme_vars["success-color"], self)
        function_layout.addWidget(self.success_color)
        
        scroll_layout.addWidget(function_group)
        
        scroll_area.setWidget(scroll_content)
        layout.addWidget(scroll_area)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.apply_button = QPushButton("Apply Theme")
        self.apply_button.clicked.connect(self.apply_theme)
        button_layout.addWidget(self.apply_button)
        
        self.save_button = QPushButton("Save Theme")
        self.save_button.clicked.connect(self.save_theme)
        button_layout.addWidget(self.save_button)
        
        self.load_button = QPushButton("Load Theme")
        self.load_button.clicked.connect(self.load_theme)
        button_layout.addWidget(self.load_button)
        
        layout.addLayout(button_layout)
    
    def on_theme_changed(self, theme_name):
        """Handle theme selection change."""
        self.current_theme = theme_name
        self.theme_vars = self.theme_manager.get_theme_variables(theme_name).copy()
        
        # Update color pickers with new theme values
        self._update_color_pickers()
    
    def _update_color_pickers(self):
        """Update all color pickers with current theme values."""
        # Brand colors
        self._update_color_picker(self.brand_color, "brand-color")
        self._update_color_picker(self.brand_color_hover, "brand-color-hover")
        self._update_color_picker(self.brand_color_active, "brand-color-active")
        self._update_color_picker(self.brand_color_focus, "brand-color-focus")
        self._update_color_picker(self.brand_color_light, "brand-color-light")
        
        # Text colors
        self._update_color_picker(self.text_color_primary, "text-color-primary")
        self._update_color_picker(self.text_color_secondary, "text-color-secondary")
        self._update_color_picker(self.text_color_placeholder, "text-color-placeholder")
        self._update_color_picker(self.text_color_disabled, "text-color-disabled")
        self._update_color_picker(self.text_color_anti, "text-color-anti")
        
        # Background colors
        self._update_color_picker(self.bg_color_page, "bg-color-page")
        self._update_color_picker(self.bg_color_container, "bg-color-container")
        self._update_color_picker(self.bg_color_component, "bg-color-component")
        self._update_color_picker(self.bg_color_component_hover, "bg-color-component-hover")
        self._update_color_picker(self.bg_color_component_active, "bg-color-component-active")
        self._update_color_picker(self.bg_color_component_disabled, "bg-color-component-disabled")
        
        # Border colors
        self._update_color_picker(self.border_level_1_color, "border-level-1-color")
        self._update_color_picker(self.border_level_2_color, "border-level-2-color")
        
        # Function colors
        self._update_color_picker(self.error_color, "error-color")
        self._update_color_picker(self.warning_color, "warning-color")
        self._update_color_picker(self.success_color, "success-color")
    
    def _update_color_picker(self, picker, var_name):
        """Update a single color picker with the current theme value."""
        color = self.theme_vars[var_name]
        picker.color = QColor(color)
        picker.color_preview.setStyleSheet(f"background-color: {color}; border: 1px solid #dcdcdc;")
    
    def get_current_theme_vars(self):
        """Get the current theme variables."""
        theme_vars = self.theme_vars.copy()
        
        # Update with current color picker values
        theme_vars["brand-color"] = self.brand_color.get_color()
        theme_vars["brand-color-hover"] = self.brand_color_hover.get_color()
        theme_vars["brand-color-active"] = self.brand_color_active.get_color()
        theme_vars["brand-color-focus"] = self.brand_color_focus.get_color()
        theme_vars["brand-color-light"] = self.brand_color_light.get_color()
        
        theme_vars["text-color-primary"] = self.text_color_primary.get_color()
        theme_vars["text-color-secondary"] = self.text_color_secondary.get_color()
        theme_vars["text-color-placeholder"] = self.text_color_placeholder.get_color()
        theme_vars["text-color-disabled"] = self.text_color_disabled.get_color()
        theme_vars["text-color-anti"] = self.text_color_anti.get_color()
        
        theme_vars["bg-color-page"] = self.bg_color_page.get_color()
        theme_vars["bg-color-container"] = self.bg_color_container.get_color()
        theme_vars["bg-color-component"] = self.bg_color_component.get_color()
        theme_vars["bg-color-component-hover"] = self.bg_color_component_hover.get_color()
        theme_vars["bg-color-component-active"] = self.bg_color_component_active.get_color()
        theme_vars["bg-color-component-disabled"] = self.bg_color_component_disabled.get_color()
        
        theme_vars["border-level-1-color"] = self.border_level_1_color.get_color()
        theme_vars["border-level-2-color"] = self.border_level_2_color.get_color()
        
        theme_vars["error-color"] = self.error_color.get_color()
        theme_vars["warning-color"] = self.warning_color.get_color()
        theme_vars["success-color"] = self.success_color.get_color()
        
        return theme_vars
    
    def apply_theme(self):
        """Apply the current theme."""
        theme_vars = self.get_current_theme_vars()
        
        # Add as a custom theme
        theme_name = f"custom_{self.current_theme}"
        self.theme_manager.add_custom_theme(theme_name, theme_vars)
        
        # Apply the theme
        self.theme_manager.apply_theme(QApplication.instance(), theme_name)
        
        # Update the combo box if needed
        if theme_name not in [self.theme_combo.itemText(i) for i in range(self.theme_combo.count())]:
            self.theme_combo.addItem(theme_name)
            self.theme_combo.setCurrentText(theme_name)
    
    def save_theme(self):
        """Save the current theme to a file."""
        theme_vars = self.get_current_theme_vars()
        
        # Get a file name to save to
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Theme",
            "",
            "JSON Files (*.json);;All Files (*)"
        )
        
        if not file_path:
            return
        
        # Add .json extension if not present
        if not file_path.lower().endswith('.json'):
            file_path += '.json'
        
        # Save the theme
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(theme_vars, f, indent=2)
            
            QMessageBox.information(
                self,
                "Theme Saved",
                f"Theme saved to {file_path}"
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Failed to save theme: {str(e)}"
            )
    
    def load_theme(self):
        """Load a theme from a file."""
        # Get a file name to load from
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Theme",
            "",
            "JSON Files (*.json);;All Files (*)"
        )
        
        if not file_path:
            return
        
        # Load the theme
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                theme_vars = json.load(f)
            
            # Add as a custom theme
            theme_name = f"custom_{os.path.splitext(os.path.basename(file_path))[0]}"
            self.theme_manager.add_custom_theme(theme_name, theme_vars)
            
            # Update the combo box
            if theme_name not in [self.theme_combo.itemText(i) for i in range(self.theme_combo.count())]:
                self.theme_combo.addItem(theme_name)
            
            # Select the new theme
            self.theme_combo.setCurrentText(theme_name)
            
            QMessageBox.information(
                self,
                "Theme Loaded",
                f"Theme loaded from {file_path}"
            )
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Failed to load theme: {str(e)}"
            )


class ControlsPreviewWidget(QWidget):
    """
    Widget for previewing controls with the current theme.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)
        
        # Buttons
        buttons_group = QGroupBox("Buttons")
        buttons_layout = QVBoxLayout(buttons_group)
        
        # Normal buttons
        normal_buttons_layout = QHBoxLayout()
        
        normal_button = QPushButton("Normal Button")
        normal_buttons_layout.addWidget(normal_button)
        
        hover_button = QPushButton("Hover Button")
        hover_button.setProperty("class", "hover")
        normal_buttons_layout.addWidget(hover_button)
        
        pressed_button = QPushButton("Pressed Button")
        pressed_button.setProperty("class", "pressed")
        normal_buttons_layout.addWidget(pressed_button)
        
        disabled_button = QPushButton("Disabled Button")
        disabled_button.setDisabled(True)
        normal_buttons_layout.addWidget(disabled_button)
        
        buttons_layout.addLayout(normal_buttons_layout)
        
        # Flat buttons
        flat_buttons_layout = QHBoxLayout()
        
        flat_button = QPushButton("Flat Button")
        flat_button.setFlat(True)
        flat_buttons_layout.addWidget(flat_button)
        
        flat_hover_button = QPushButton("Flat Hover")
        flat_hover_button.setFlat(True)
        flat_hover_button.setProperty("class", "hover")
        flat_buttons_layout.addWidget(flat_hover_button)
        
        flat_pressed_button = QPushButton("Flat Pressed")
        flat_pressed_button.setFlat(True)
        flat_pressed_button.setProperty("class", "pressed")
        flat_buttons_layout.addWidget(flat_pressed_button)
        
        flat_disabled_button = QPushButton("Flat Disabled")
        flat_disabled_button.setFlat(True)
        flat_disabled_button.setDisabled(True)
        flat_buttons_layout.addWidget(flat_disabled_button)
        
        buttons_layout.addLayout(flat_buttons_layout)
        
        layout.addWidget(buttons_group)
        
        # Text inputs
        inputs_group = QGroupBox("Text Inputs")
        inputs_layout = QVBoxLayout(inputs_group)
        
        # Line edits
        line_edits_layout = QHBoxLayout()
        
        normal_line_edit = QLineEdit()
        normal_line_edit.setPlaceholderText("Normal Line Edit")
        line_edits_layout.addWidget(normal_line_edit)
        
        focused_line_edit = QLineEdit()
        focused_line_edit.setPlaceholderText("Focused Line Edit")
        focused_line_edit.setFocus()
        line_edits_layout.addWidget(focused_line_edit)
        
        disabled_line_edit = QLineEdit()
        disabled_line_edit.setPlaceholderText("Disabled Line Edit")
        disabled_line_edit.setDisabled(True)
        line_edits_layout.addWidget(disabled_line_edit)
        
        inputs_layout.addLayout(line_edits_layout)
        
        # Text edits
        text_edits_layout = QHBoxLayout()
        
        normal_text_edit = QTextEdit()
        normal_text_edit.setPlaceholderText("Normal Text Edit")
        text_edits_layout.addWidget(normal_text_edit)
        
        disabled_text_edit = QTextEdit()
        disabled_text_edit.setPlaceholderText("Disabled Text Edit")
        disabled_text_edit.setDisabled(True)
        text_edits_layout.addWidget(disabled_text_edit)
        
        inputs_layout.addLayout(text_edits_layout)
        
        layout.addWidget(inputs_group)
        
        # Selection controls
        selection_group = QGroupBox("Selection Controls")
        selection_layout = QVBoxLayout(selection_group)
        
        # Checkboxes
        checkboxes_layout = QHBoxLayout()
        
        unchecked_checkbox = QCheckBox("Unchecked")
        checkboxes_layout.addWidget(unchecked_checkbox)
        
        checked_checkbox = QCheckBox("Checked")
        checked_checkbox.setChecked(True)
        checkboxes_layout.addWidget(checked_checkbox)
        
        disabled_unchecked_checkbox = QCheckBox("Disabled Unchecked")
        disabled_unchecked_checkbox.setDisabled(True)
        checkboxes_layout.addWidget(disabled_unchecked_checkbox)
        
        disabled_checked_checkbox = QCheckBox("Disabled Checked")
        disabled_checked_checkbox.setChecked(True)
        disabled_checked_checkbox.setDisabled(True)
        checkboxes_layout.addWidget(disabled_checked_checkbox)
        
        selection_layout.addLayout(checkboxes_layout)
        
        # Radio buttons
        radio_buttons_layout = QHBoxLayout()
        
        unchecked_radio = QRadioButton("Unchecked")
        radio_buttons_layout.addWidget(unchecked_radio)
        
        checked_radio = QRadioButton("Checked")
        checked_radio.setChecked(True)
        radio_buttons_layout.addWidget(checked_radio)
        
        disabled_unchecked_radio = QRadioButton("Disabled Unchecked")
        disabled_unchecked_radio.setDisabled(True)
        radio_buttons_layout.addWidget(disabled_unchecked_radio)
        
        disabled_checked_radio = QRadioButton("Disabled Checked")
        disabled_checked_radio.setChecked(True)
        disabled_checked_radio.setDisabled(True)
        radio_buttons_layout.addWidget(disabled_checked_radio)
        
        selection_layout.addLayout(radio_buttons_layout)
        
        # Combo boxes
        combo_boxes_layout = QHBoxLayout()
        
        normal_combo = QComboBox()
        normal_combo.addItems(["Item 1", "Item 2", "Item 3"])
        combo_boxes_layout.addWidget(normal_combo)
        
        disabled_combo = QComboBox()
        disabled_combo.addItems(["Item 1", "Item 2", "Item 3"])
        disabled_combo.setDisabled(True)
        combo_boxes_layout.addWidget(disabled_combo)
        
        selection_layout.addLayout(combo_boxes_layout)
        
        layout.addWidget(selection_group)


class MainWindow(QMainWindow):
    """
    Main window for the theme demo.
    """
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt TDesign Theme Demo")
        self.resize(1000, 800)
        
        # Create central widget with tabs
        self.central_widget = QTabWidget()
        self.setCentralWidget(self.central_widget)
        
        # Theme editor tab
        self.theme_editor = ThemeEditorWidget(get_theme_manager())
        self.central_widget.addTab(self.theme_editor, "Theme Editor")
        
        # Controls preview tab
        self.controls_preview = ControlsPreviewWidget()
        self.central_widget.addTab(self.controls_preview, "Controls Preview")


def main():
    app = QApplication(sys.argv)
    
    # Apply TDesign style to the application
    pyqt_tdesign.apply_tdesign_style(app)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()