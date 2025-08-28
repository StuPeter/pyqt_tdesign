"""
Form controls demo of PyQt TDesign style library.
"""

import sys
import os

# Add the parent directory to the Python path so we can import pyqt_tdesign
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QCheckBox, QRadioButton, QComboBox, QSpinBox, QDoubleSpinBox, QSlider,
    QGroupBox, QLabel, QFrame, QPushButton
)
from PyQt5.QtCore import Qt

# Import the PyQt TDesign style library
import pyqt_tdesign


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt TDesign Form Controls Demo")
        self.resize(800, 600)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Add heading
        heading = QLabel("PyQt TDesign Form Controls Demo")
        heading.setProperty("heading", "h1")
        main_layout.addWidget(heading)
        
        # Add description
        description = QLabel("This demo showcases the TDesign-styled form controls.")
        description.setProperty("text", "secondary")
        main_layout.addWidget(description)
        
        # Add horizontal line
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        main_layout.addWidget(line)
        
        # Create checkbox group
        checkbox_group = QGroupBox("Checkboxes")
        checkbox_layout = QVBoxLayout(checkbox_group)
        
        # Normal checkbox
        normal_checkbox = QCheckBox("Normal Checkbox")
        checkbox_layout.addWidget(normal_checkbox)
        
        # Checked checkbox
        checked_checkbox = QCheckBox("Checked Checkbox")
        checked_checkbox.setChecked(True)
        checkbox_layout.addWidget(checked_checkbox)
        
        # Disabled checkbox
        disabled_checkbox = QCheckBox("Disabled Checkbox")
        disabled_checkbox.setDisabled(True)
        checkbox_layout.addWidget(disabled_checkbox)
        
        # Disabled checked checkbox
        disabled_checked_checkbox = QCheckBox("Disabled Checked Checkbox")
        disabled_checked_checkbox.setChecked(True)
        disabled_checked_checkbox.setDisabled(True)
        checkbox_layout.addWidget(disabled_checked_checkbox)
        
        main_layout.addWidget(checkbox_group)
        
        # Create radio button group
        radio_group = QGroupBox("Radio Buttons")
        radio_layout = QVBoxLayout(radio_group)
        
        # Normal radio button
        normal_radio = QRadioButton("Normal Radio Button")
        radio_layout.addWidget(normal_radio)
        
        # Checked radio button
        checked_radio = QRadioButton("Checked Radio Button")
        checked_radio.setChecked(True)
        radio_layout.addWidget(checked_radio)
        
        # Disabled radio button
        disabled_radio = QRadioButton("Disabled Radio Button")
        disabled_radio.setDisabled(True)
        radio_layout.addWidget(disabled_radio)
        
        # Disabled checked radio button
        disabled_checked_radio = QRadioButton("Disabled Checked Radio Button")
        disabled_checked_radio.setChecked(True)
        disabled_checked_radio.setDisabled(True)
        radio_layout.addWidget(disabled_checked_radio)
        
        main_layout.addWidget(radio_group)
        
        # Create combo box group
        combo_group = QGroupBox("Combo Boxes")
        combo_layout = QGridLayout(combo_group)
        
        # Normal combo box
        combo_layout.addWidget(QLabel("Normal Combo Box:"), 0, 0)
        normal_combo = QComboBox()
        normal_combo.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        combo_layout.addWidget(normal_combo, 0, 1)
        
        # Small combo box
        combo_layout.addWidget(QLabel("Small Combo Box:"), 1, 0)
        small_combo = QComboBox()
        small_combo.setProperty("size", "small")
        small_combo.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        combo_layout.addWidget(small_combo, 1, 1)
        
        # Large combo box
        combo_layout.addWidget(QLabel("Large Combo Box:"), 2, 0)
        large_combo = QComboBox()
        large_combo.setProperty("size", "large")
        large_combo.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        combo_layout.addWidget(large_combo, 2, 1)
        
        # Disabled combo box
        combo_layout.addWidget(QLabel("Disabled Combo Box:"), 3, 0)
        disabled_combo = QComboBox()
        disabled_combo.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        disabled_combo.setDisabled(True)
        combo_layout.addWidget(disabled_combo, 3, 1)
        
        main_layout.addWidget(combo_group)
        
        # Create spin box group
        spin_group = QGroupBox("Spin Boxes")
        spin_layout = QGridLayout(spin_group)
        
        # Normal spin box
        spin_layout.addWidget(QLabel("QSpinBox:"), 0, 0)
        normal_spin = QSpinBox()
        normal_spin.setRange(0, 100)
        normal_spin.setValue(50)
        spin_layout.addWidget(normal_spin, 0, 1)
        
        # Double spin box
        spin_layout.addWidget(QLabel("QDoubleSpinBox:"), 1, 0)
        double_spin = QDoubleSpinBox()
        double_spin.setRange(0.0, 100.0)
        double_spin.setValue(25.5)
        double_spin.setDecimals(2)
        spin_layout.addWidget(double_spin, 1, 1)
        
        # Disabled spin box
        spin_layout.addWidget(QLabel("Disabled QSpinBox:"), 2, 0)
        disabled_spin = QSpinBox()
        disabled_spin.setRange(0, 100)
        disabled_spin.setValue(75)
        disabled_spin.setDisabled(True)
        spin_layout.addWidget(disabled_spin, 2, 1)
        
        main_layout.addWidget(spin_group)
        
        # Create slider group
        slider_group = QGroupBox("Sliders")
        slider_layout = QGridLayout(slider_group)
        
        # Horizontal slider
        slider_layout.addWidget(QLabel("Horizontal Slider:"), 0, 0)
        horizontal_slider = QSlider(Qt.Horizontal)
        horizontal_slider.setRange(0, 100)
        horizontal_slider.setValue(40)
        slider_layout.addWidget(horizontal_slider, 0, 1)
        
        # Vertical slider
        slider_layout.addWidget(QLabel("Vertical Slider:"), 1, 0)
        vertical_slider_container = QWidget()
        vertical_slider_layout = QHBoxLayout(vertical_slider_container)
        vertical_slider = QSlider(Qt.Vertical)
        vertical_slider.setRange(0, 100)
        vertical_slider.setValue(60)
        vertical_slider.setMinimumHeight(100)
        vertical_slider_layout.addWidget(vertical_slider)
        vertical_slider_layout.addStretch()
        slider_layout.addWidget(vertical_slider_container, 1, 1)
        
        # Disabled slider
        slider_layout.addWidget(QLabel("Disabled Slider:"), 2, 0)
        disabled_slider = QSlider(Qt.Horizontal)
        disabled_slider.setRange(0, 100)
        disabled_slider.setValue(50)
        disabled_slider.setDisabled(True)
        slider_layout.addWidget(disabled_slider, 2, 1)
        
        main_layout.addWidget(slider_group)
        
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
        pyqt_tdesign.set_theme(QApplication.instance(), theme)


def main():
    app = QApplication(sys.argv)
    
    # Apply TDesign style to the application
    pyqt_tdesign.apply_tdesign_style(app)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()