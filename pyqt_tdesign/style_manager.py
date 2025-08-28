"""
Style manager for PyQt TDesign.
"""

import os
import json
import re
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QObject, pyqtSignal, QFile, QTextStream

from .variables import LIGHT_THEME, DARK_THEME, TYPOGRAPHY, SPACING, RADIUS, COMPONENT_SIZE, COMPONENT_PADDING


class ThemeManager(QObject):
    """
    Manages themes for the application.
    """
    theme_changed = pyqtSignal(str)  # Signal emitted when theme changes
    
    def __init__(self):
        super().__init__()
        self._current_theme = "light"
        self._themes = {
            "light": self._prepare_theme_variables(LIGHT_THEME),
            "dark": self._prepare_theme_variables(DARK_THEME)
        }
        self._custom_themes = {}
        self._style_sheets = {}
        self._load_style_sheets()
    
    def _prepare_theme_variables(self, theme_dict):
        """
        Prepare theme variables by merging with typography, spacing, etc.
        
        Args:
            theme_dict: The theme dictionary.
        
        Returns:
            dict: The merged theme variables.
        """
        # Merge all variable dictionaries
        merged = {}
        merged.update(theme_dict)
        merged.update(TYPOGRAPHY)
        merged.update(SPACING)
        merged.update(RADIUS)
        merged.update(COMPONENT_SIZE)
        merged.update(COMPONENT_PADDING)
        return merged
    
    def _load_style_sheets(self):
        """Load all QSS files."""
        base_dir = os.path.dirname(os.path.abspath(__file__))
        styles_dir = os.path.join(base_dir, "styles")
        
        # Load all QSS files
        for filename in os.listdir(styles_dir):
            if filename.endswith(".qss"):
                file_path = os.path.join(styles_dir, filename)
                with open(file_path, "r", encoding="utf-8") as f:
                    self._style_sheets[filename] = f.read()
    
    def get_theme_variables(self, theme_name=None):
        """
        Get the variables for the specified theme.
        
        Args:
            theme_name: The name of the theme. If None, uses the current theme.
        
        Returns:
            dict: The theme variables.
        """
        if theme_name is None:
            theme_name = self._current_theme
        
        if theme_name in self._themes:
            return self._themes[theme_name]
        elif theme_name in self._custom_themes:
            return self._custom_themes[theme_name]
        else:
            return self._themes["light"]  # Default to light theme
    
    def apply_theme(self, app, theme_name=None):
        """
        Apply the specified theme to the application.
        
        Args:
            app: The QApplication instance.
            theme_name: The name of the theme. If None, uses the current theme.
        """
        if theme_name is not None:
            self._current_theme = theme_name
        
        theme_vars = self.get_theme_variables()
        
        # Combine all style sheets
        combined_qss = ""
        for qss_name, qss_content in self._style_sheets.items():
            # Replace variables in the QSS content
            processed_qss = qss_content
            
            # First, replace ${var_name} format with a temporary placeholder to avoid conflicts
            pattern = r'\${([a-zA-Z0-9_]+)}'
            matches = re.findall(pattern, processed_qss)
            for var_name in matches:
                if var_name in theme_vars:
                    placeholder = f"__TEMP_VAR_{var_name}__"
                    processed_qss = processed_qss.replace(f"${{{var_name}}}", placeholder)
            
            # Then replace $var-name format with actual values
            # Convert underscores to hyphens for variable names
            for var_name, var_value in theme_vars.items():
                hyphen_var_name = var_name.replace("_", "-")
                processed_qss = processed_qss.replace(f"${hyphen_var_name}", var_value)
            
            # Replace $var_name format with actual values
            for var_name, var_value in theme_vars.items():
                processed_qss = processed_qss.replace(f"${var_name}", var_value)
            
            # Finally, replace the temporary placeholders with actual values
            for var_name in matches:
                if var_name in theme_vars:
                    placeholder = f"__TEMP_VAR_{var_name}__"
                    processed_qss = processed_qss.replace(placeholder, theme_vars[var_name])
            
            combined_qss += processed_qss + "\n\n"
        
        # Apply the combined style sheet to the application
        app.setStyleSheet(combined_qss)
        
        # Emit the theme changed signal
        self.theme_changed.emit(self._current_theme)
    
    def get_current_theme(self):
        """
        Get the name of the current theme.
        
        Returns:
            str: The name of the current theme.
        """
        return self._current_theme
    
    def get_available_themes(self):
        """
        Get a list of all available themes.
        
        Returns:
            list: A list of theme names.
        """
        return list(self._themes.keys()) + list(self._custom_themes.keys())
    
    def add_custom_theme(self, name, variables):
        """
        Add a custom theme.
        
        Args:
            name: The name of the theme.
            variables: The theme variables.
        """
        self._custom_themes[name] = self._prepare_theme_variables(variables)
    
    def remove_custom_theme(self, name):
        """
        Remove a custom theme.
        
        Args:
            name: The name of the theme.
        
        Returns:
            bool: True if the theme was removed, False otherwise.
        """
        if name in self._custom_themes:
            del self._custom_themes[name]
            return True
        return False
    
    def save_custom_theme(self, name, file_path):
        """
        Save a custom theme to a file.
        
        Args:
            name: The name of the theme.
            file_path: The path to save the theme to.
        
        Returns:
            bool: True if the theme was saved, False otherwise.
        """
        if name not in self._custom_themes:
            return False
        
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(self._custom_themes[name], f, indent=2)
            return True
        except Exception:
            return False
    
    def load_custom_theme(self, file_path, name=None):
        """
        Load a custom theme from a file.
        
        Args:
            file_path: The path to load the theme from.
            name: The name to give the theme. If None, uses the filename.
        
        Returns:
            bool: True if the theme was loaded, False otherwise.
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                theme_vars = json.load(f)
            
            if name is None:
                name = os.path.splitext(os.path.basename(file_path))[0]
            
            self._custom_themes[name] = self._prepare_theme_variables(theme_vars)
            return True
        except Exception:
            return False


# Create a singleton instance
_theme_manager = ThemeManager()


def apply_tdesign_style(app, theme_name=None):
    """
    Apply TDesign style to the application.
    
    Args:
        app: The QApplication instance.
        theme_name: The name of the theme. If None, uses the current theme.
    """
    _theme_manager.apply_theme(app, theme_name)


def get_theme_manager():
    """
    Get the theme manager instance.
    
    Returns:
        ThemeManager: The theme manager instance.
    """
    return _theme_manager