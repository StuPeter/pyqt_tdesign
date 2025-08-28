"""
Components demo for PyQt TDesign style library.
"""

import sys
import os

# Add the parent directory to the Python path so we can import pyqt_tdesign
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QTabWidget, QScrollArea
)
from PyQt5.QtCore import Qt

# Import the PyQt TDesign style library
import pyqt_tdesign
from pyqt_tdesign.components.basic import (
    TButton, TLabel, TLineEdit, TTextEdit, TPlainTextEdit
)
from pyqt_tdesign.components.form import (
    TCheckBox, TRadioButton, TComboBox, TSpinBox, TDoubleSpinBox,
    TSlider, TProgressBar
)
from pyqt_tdesign.components.container import (
    TTabWidget, TGroupBox, TFrame, TScrollArea, TSplitter
)


class BasicComponentsWidget(QWidget):
    """
    Widget for demonstrating basic components.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)
        
        # Buttons
        buttons_group = TGroupBox("Buttons", variant="card")
        buttons_layout = QVBoxLayout(buttons_group)
        
        # Button variants
        variants_layout = QHBoxLayout()
        
        primary_button = TButton("Primary", variant="primary")
        variants_layout.addWidget(primary_button)
        
        secondary_button = TButton("Secondary", variant="secondary")
        variants_layout.addWidget(secondary_button)
        
        text_button = TButton("Text", variant="text")
        variants_layout.addWidget(text_button)
        
        outline_button = TButton("Outline", variant="outline")
        variants_layout.addWidget(outline_button)
        
        buttons_layout.addLayout(variants_layout)
        
        # Button sizes
        sizes_layout = QHBoxLayout()
        
        small_button = TButton("Small", size="small")
        sizes_layout.addWidget(small_button)
        
        medium_button = TButton("Medium", size="medium")
        sizes_layout.addWidget(medium_button)
        
        large_button = TButton("Large", size="large")
        sizes_layout.addWidget(large_button)
        
        buttons_layout.addLayout(sizes_layout)
        
        layout.addWidget(buttons_group)
        
        # Labels
        labels_group = TGroupBox("Labels", variant="card")
        labels_layout = QVBoxLayout(labels_group)
        
        title_label = TLabel("Title Label", variant="title")
        labels_layout.addWidget(title_label)
        
        subtitle_label = TLabel("Subtitle Label", variant="subtitle")
        labels_layout.addWidget(subtitle_label)
        
        body_label = TLabel("Body Label", variant="body")
        labels_layout.addWidget(body_label)
        
        caption_label = TLabel("Caption Label", variant="caption")
        labels_layout.addWidget(caption_label)
        
        layout.addWidget(labels_group)
        
        # Text inputs
        inputs_group = TGroupBox("Text Inputs", variant="card")
        inputs_layout = QVBoxLayout(inputs_group)
        
        # Line edits
        line_edits_layout = QHBoxLayout()
        
        default_line_edit = TLineEdit("Default", status="default")
        line_edits_layout.addWidget(default_line_edit)
        
        success_line_edit = TLineEdit("Success", status="success")
        line_edits_layout.addWidget(success_line_edit)
        
        warning_line_edit = TLineEdit("Warning", status="warning")
        line_edits_layout.addWidget(warning_line_edit)
        
        error_line_edit = TLineEdit("Error", status="error")
        line_edits_layout.addWidget(error_line_edit)
        
        inputs_layout.addLayout(line_edits_layout)
        
        # Line edit sizes
        line_edit_sizes_layout = QHBoxLayout()
        
        small_line_edit = TLineEdit("Small", size="small")
        line_edit_sizes_layout.addWidget(small_line_edit)
        
        medium_line_edit = TLineEdit("Medium", size="medium")
        line_edit_sizes_layout.addWidget(medium_line_edit)
        
        large_line_edit = TLineEdit("Large", size="large")
        line_edit_sizes_layout.addWidget(large_line_edit)
        
        inputs_layout.addLayout(line_edit_sizes_layout)
        
        # Text edits
        text_edits_layout = QHBoxLayout()
        
        default_text_edit = TTextEdit("Default text edit content", status="default")
        text_edits_layout.addWidget(default_text_edit)
        
        success_text_edit = TTextEdit("Success text edit content", status="success")
        text_edits_layout.addWidget(success_text_edit)
        
        inputs_layout.addLayout(text_edits_layout)
        
        # Plain text edits
        plain_text_edits_layout = QHBoxLayout()
        
        default_plain_text_edit = TPlainTextEdit("Default plain text edit content", status="default")
        plain_text_edits_layout.addWidget(default_plain_text_edit)
        
        warning_plain_text_edit = TPlainTextEdit("Warning plain text edit content", status="warning")
        plain_text_edits_layout.addWidget(warning_plain_text_edit)
        
        inputs_layout.addLayout(plain_text_edits_layout)
        
        layout.addWidget(inputs_group)


class FormComponentsWidget(QWidget):
    """
    Widget for demonstrating form components.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)
        
        # Checkboxes
        checkboxes_group = TGroupBox("Checkboxes", variant="card")
        checkboxes_layout = QVBoxLayout(checkboxes_group)
        
        # Checkbox sizes
        checkbox_sizes_layout = QHBoxLayout()
        
        small_checkbox = TCheckBox("Small Checkbox", size="small")
        checkbox_sizes_layout.addWidget(small_checkbox)
        
        medium_checkbox = TCheckBox("Medium Checkbox", size="medium")
        medium_checkbox.setChecked(True)
        checkbox_sizes_layout.addWidget(medium_checkbox)
        
        large_checkbox = TCheckBox("Large Checkbox", size="large")
        checkbox_sizes_layout.addWidget(large_checkbox)
        
        checkboxes_layout.addLayout(checkbox_sizes_layout)
        
        layout.addWidget(checkboxes_group)
        
        # Radio buttons
        radio_buttons_group = TGroupBox("Radio Buttons", variant="card")
        radio_buttons_layout = QVBoxLayout(radio_buttons_group)
        
        # Radio button sizes
        radio_button_sizes_layout = QHBoxLayout()
        
        small_radio_button = TRadioButton("Small Radio Button", size="small")
        radio_button_sizes_layout.addWidget(small_radio_button)
        
        medium_radio_button = TRadioButton("Medium Radio Button", size="medium")
        medium_radio_button.setChecked(True)
        radio_button_sizes_layout.addWidget(medium_radio_button)
        
        large_radio_button = TRadioButton("Large Radio Button", size="large")
        radio_button_sizes_layout.addWidget(large_radio_button)
        
        radio_buttons_layout.addLayout(radio_button_sizes_layout)
        
        layout.addWidget(radio_buttons_group)
        
        # Combo boxes
        combo_boxes_group = TGroupBox("Combo Boxes", variant="card")
        combo_boxes_layout = QVBoxLayout(combo_boxes_group)
        
        # Combo box statuses
        combo_box_statuses_layout = QHBoxLayout()
        
        default_combo_box = TComboBox(status="default")
        default_combo_box.addItems(["Default Item 1", "Default Item 2", "Default Item 3"])
        combo_box_statuses_layout.addWidget(default_combo_box)
        
        success_combo_box = TComboBox(status="success")
        success_combo_box.addItems(["Success Item 1", "Success Item 2", "Success Item 3"])
        combo_box_statuses_layout.addWidget(success_combo_box)
        
        warning_combo_box = TComboBox(status="warning")
        warning_combo_box.addItems(["Warning Item 1", "Warning Item 2", "Warning Item 3"])
        combo_box_statuses_layout.addWidget(warning_combo_box)
        
        error_combo_box = TComboBox(status="error")
        error_combo_box.addItems(["Error Item 1", "Error Item 2", "Error Item 3"])
        combo_box_statuses_layout.addWidget(error_combo_box)
        
        combo_boxes_layout.addLayout(combo_box_statuses_layout)
        
        # Combo box sizes
        combo_box_sizes_layout = QHBoxLayout()
        
        small_combo_box = TComboBox(size="small")
        small_combo_box.addItems(["Small Item 1", "Small Item 2", "Small Item 3"])
        combo_box_sizes_layout.addWidget(small_combo_box)
        
        medium_combo_box = TComboBox(size="medium")
        medium_combo_box.addItems(["Medium Item 1", "Medium Item 2", "Medium Item 3"])
        combo_box_sizes_layout.addWidget(medium_combo_box)
        
        large_combo_box = TComboBox(size="large")
        large_combo_box.addItems(["Large Item 1", "Large Item 2", "Large Item 3"])
        combo_box_sizes_layout.addWidget(large_combo_box)
        
        combo_boxes_layout.addLayout(combo_box_sizes_layout)
        
        layout.addWidget(combo_boxes_group)
        
        # Spin boxes
        spin_boxes_group = TGroupBox("Spin Boxes", variant="card")
        spin_boxes_layout = QVBoxLayout(spin_boxes_group)
        
        # Spin box statuses
        spin_box_statuses_layout = QHBoxLayout()
        
        default_spin_box = TSpinBox(status="default")
        default_spin_box.setValue(42)
        spin_box_statuses_layout.addWidget(default_spin_box)
        
        success_spin_box = TSpinBox(status="success")
        success_spin_box.setValue(100)
        spin_box_statuses_layout.addWidget(success_spin_box)
        
        warning_spin_box = TSpinBox(status="warning")
        warning_spin_box.setValue(50)
        spin_box_statuses_layout.addWidget(warning_spin_box)
        
        error_spin_box = TSpinBox(status="error")
        error_spin_box.setValue(0)
        spin_box_statuses_layout.addWidget(error_spin_box)
        
        spin_boxes_layout.addLayout(spin_box_statuses_layout)
        
        # Double spin box statuses
        double_spin_box_statuses_layout = QHBoxLayout()
        
        default_double_spin_box = TDoubleSpinBox(status="default")
        default_double_spin_box.setValue(3.14)
        double_spin_box_statuses_layout.addWidget(default_double_spin_box)
        
        success_double_spin_box = TDoubleSpinBox(status="success")
        success_double_spin_box.setValue(2.71)
        double_spin_box_statuses_layout.addWidget(success_double_spin_box)
        
        spin_boxes_layout.addLayout(double_spin_box_statuses_layout)
        
        layout.addWidget(spin_boxes_group)
        
        # Sliders
        sliders_group = TGroupBox("Sliders", variant="card")
        sliders_layout = QVBoxLayout(sliders_group)
        
        # Slider sizes
        slider_sizes_layout = QVBoxLayout()
        
        small_slider = TSlider(Qt.Horizontal, size="small")
        small_slider.setValue(25)
        slider_sizes_layout.addWidget(small_slider)
        
        medium_slider = TSlider(Qt.Horizontal, size="medium")
        medium_slider.setValue(50)
        slider_sizes_layout.addWidget(medium_slider)
        
        large_slider = TSlider(Qt.Horizontal, size="large")
        large_slider.setValue(75)
        slider_sizes_layout.addWidget(large_slider)
        
        sliders_layout.addLayout(slider_sizes_layout)
        
        layout.addWidget(sliders_group)
        
        # Progress bars
        progress_bars_group = TGroupBox("Progress Bars", variant="card")
        progress_bars_layout = QVBoxLayout(progress_bars_group)
        
        # Progress bar sizes
        progress_bar_sizes_layout = QVBoxLayout()
        
        small_progress_bar = TProgressBar(size="small")
        small_progress_bar.setValue(25)
        progress_bar_sizes_layout.addWidget(small_progress_bar)
        
        medium_progress_bar = TProgressBar(size="medium")
        medium_progress_bar.setValue(50)
        progress_bar_sizes_layout.addWidget(medium_progress_bar)
        
        large_progress_bar = TProgressBar(size="large")
        large_progress_bar.setValue(75)
        progress_bar_sizes_layout.addWidget(large_progress_bar)
        
        progress_bars_layout.addLayout(progress_bar_sizes_layout)
        
        layout.addWidget(progress_bars_group)


class ContainerComponentsWidget(QWidget):
    """
    Widget for demonstrating container components.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
    
    def _init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)
        
        # Tab widgets
        tab_widgets_group = TGroupBox("Tab Widgets", variant="card")
        tab_widgets_layout = QVBoxLayout(tab_widgets_group)
        
        # Card tab widget
        card_tab_widget = TTabWidget(variant="card")
        card_tab_widget.addTab(QWidget(), "Tab 1")
        card_tab_widget.addTab(QWidget(), "Tab 2")
        card_tab_widget.addTab(QWidget(), "Tab 3")
        tab_widgets_layout.addWidget(card_tab_widget)
        
        # Line tab widget
        line_tab_widget = TTabWidget(variant="line")
        line_tab_widget.addTab(QWidget(), "Tab 1")
        line_tab_widget.addTab(QWidget(), "Tab 2")
        line_tab_widget.addTab(QWidget(), "Tab 3")
        tab_widgets_layout.addWidget(line_tab_widget)
        
        layout.addWidget(tab_widgets_group)
        
        # Group boxes
        group_boxes_group = TGroupBox("Group Boxes", variant="card")
        group_boxes_layout = QHBoxLayout(group_boxes_group)
        
        # Default group box
        default_group_box = TGroupBox("Default Group Box", variant="default")
        default_group_box_layout = QVBoxLayout(default_group_box)
        default_group_box_layout.addWidget(QLabel("Content"))
        group_boxes_layout.addWidget(default_group_box)
        
        # Card group box
        card_group_box = TGroupBox("Card Group Box", variant="card")
        card_group_box_layout = QVBoxLayout(card_group_box)
        card_group_box_layout.addWidget(QLabel("Content"))
        group_boxes_layout.addWidget(card_group_box)
        
        layout.addWidget(group_boxes_group)
        
        # Frames
        frames_group = TGroupBox("Frames", variant="card")
        frames_layout = QHBoxLayout(frames_group)
        
        # Default frame
        default_frame = TFrame(variant="default")
        default_frame_layout = QVBoxLayout(default_frame)
        default_frame_layout.addWidget(QLabel("Default Frame"))
        frames_layout.addWidget(default_frame)
        
        # Card frame
        card_frame = TFrame(variant="card")
        card_frame_layout = QVBoxLayout(card_frame)
        card_frame_layout.addWidget(QLabel("Card Frame"))
        frames_layout.addWidget(card_frame)
        
        # Well frame
        well_frame = TFrame(variant="well")
        well_frame_layout = QVBoxLayout(well_frame)
        well_frame_layout.addWidget(QLabel("Well Frame"))
        frames_layout.addWidget(well_frame)
        
        layout.addWidget(frames_group)
        
        # Scroll areas
        scroll_areas_group = TGroupBox("Scroll Areas", variant="card")
        scroll_areas_layout = QHBoxLayout(scroll_areas_group)
        
        # Default scroll area
        default_scroll_area = TScrollArea(variant="default")
        default_scroll_content = QWidget()
        default_scroll_content.setMinimumHeight(200)
        default_scroll_content_layout = QVBoxLayout(default_scroll_content)
        for i in range(10):
            default_scroll_content_layout.addWidget(QLabel(f"Default Scroll Area Item {i+1}"))
        default_scroll_area.setWidget(default_scroll_content)
        default_scroll_area.setWidgetResizable(True)
        scroll_areas_layout.addWidget(default_scroll_area)
        
        # Card scroll area
        card_scroll_area = TScrollArea(variant="card")
        card_scroll_content = QWidget()
        card_scroll_content.setMinimumHeight(200)
        card_scroll_content_layout = QVBoxLayout(card_scroll_content)
        for i in range(10):
            card_scroll_content_layout.addWidget(QLabel(f"Card Scroll Area Item {i+1}"))
        card_scroll_area.setWidget(card_scroll_content)
        card_scroll_area.setWidgetResizable(True)
        scroll_areas_layout.addWidget(card_scroll_area)
        
        layout.addWidget(scroll_areas_group)
        
        # Splitters
        splitters_group = TGroupBox("Splitters", variant="card")
        splitters_layout = QVBoxLayout(splitters_group)
        
        # Default splitter
        default_splitter = TSplitter(Qt.Horizontal, variant="default")
        default_splitter.addWidget(QLabel("Left"))
        default_splitter.addWidget(QLabel("Right"))
        splitters_layout.addWidget(default_splitter)
        
        # Line splitter
        line_splitter = TSplitter(Qt.Horizontal, variant="line")
        line_splitter.addWidget(QLabel("Left"))
        line_splitter.addWidget(QLabel("Right"))
        splitters_layout.addWidget(line_splitter)
        
        layout.addWidget(splitters_group)


class MainWindow(QMainWindow):
    """
    Main window for the components demo.
    """
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt TDesign Components Demo")
        self.resize(1000, 800)
        
        # Create central widget with tabs
        self.central_widget = QTabWidget()
        self.setCentralWidget(self.central_widget)
        
        # Basic components tab
        self.basic_components = BasicComponentsWidget()
        scroll_area = QScrollArea()
        scroll_area.setWidget(self.basic_components)
        scroll_area.setWidgetResizable(True)
        self.central_widget.addTab(scroll_area, "Basic Components")
        
        # Form components tab
        self.form_components = FormComponentsWidget()
        scroll_area = QScrollArea()
        scroll_area.setWidget(self.form_components)
        scroll_area.setWidgetResizable(True)
        self.central_widget.addTab(scroll_area, "Form Components")
        
        # Container components tab
        self.container_components = ContainerComponentsWidget()
        scroll_area = QScrollArea()
        scroll_area.setWidget(self.container_components)
        scroll_area.setWidgetResizable(True)
        self.central_widget.addTab(scroll_area, "Container Components")


def main():
    app = QApplication(sys.argv)
    
    # Apply TDesign style to the application
    pyqt_tdesign.apply_tdesign_style(app)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()