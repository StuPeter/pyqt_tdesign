"""
QSS template system for PyQt TDesign.
This module provides functions to generate QSS stylesheets from templates.
"""

import os
from string import Template
from typing import Dict, Any, Optional

from .variables import LIGHT_THEME, DARK_THEME, TYPOGRAPHY, SPACING, RADIUS, COMPONENT_SIZE, COMPONENT_PADDING


class QssTemplate:
    """
    QSS template system that handles variable substitution in QSS files.
    """
    
    def __init__(self, theme: str = "light"):
        """
        Initialize the QSS template system.
        
        Args:
            theme: The theme to use, either "light" or "dark".
        """
        self.theme = theme
        self.variables = self._get_theme_variables(theme)
    
    def _get_theme_variables(self, theme: str) -> Dict[str, str]:
        """
        Get the variables for the specified theme.
        
        Args:
            theme: The theme to get variables for.
            
        Returns:
            A dictionary of variables for the theme.
        """
        # Start with the base variables
        variables = {}
        
        # Add typography, spacing, and radius variables
        variables.update(TYPOGRAPHY)
        variables.update(SPACING)
        variables.update(RADIUS)
        variables.update(COMPONENT_SIZE)
        variables.update(COMPONENT_PADDING)
        
        # Add theme-specific variables
        if theme.lower() == "dark":
            variables.update(DARK_THEME)
        else:
            variables.update(LIGHT_THEME)
        
        return variables
    
    def set_theme(self, theme: str) -> None:
        """
        Set the theme for the QSS template system.
        
        Args:
            theme: The theme to use, either "light" or "dark".
        """
        self.theme = theme
        self.variables = self._get_theme_variables(theme)
    
    def render_string(self, template_string: str) -> str:
        """
        Render a QSS template string with the current theme variables.
        
        Args:
            template_string: The template string to render.
            
        Returns:
            The rendered QSS string.
        """
        template = Template(template_string)
        return template.safe_substitute(self.variables)
    
    def render_file(self, template_path: str) -> str:
        """
        Render a QSS template file with the current theme variables.
        
        Args:
            template_path: The path to the template file.
            
        Returns:
            The rendered QSS string.
        """
        with open(template_path, 'r', encoding='utf-8') as f:
            template_string = f.read()
        
        return self.render_string(template_string)
    
    def render_package_file(self, filename: str) -> str:
        """
        Render a QSS template file from the package's styles directory.
        
        Args:
            filename: The name of the template file in the styles directory.
            
        Returns:
            The rendered QSS string.
        """
        package_dir = os.path.dirname(os.path.abspath(__file__))
        template_path = os.path.join(package_dir, 'styles', filename)
        
        return self.render_file(template_path)


# Create a default instance for easy access
default_template = QssTemplate()


def render_qss_string(template_string: str, theme: Optional[str] = None) -> str:
    """
    Render a QSS template string with the specified theme.
    
    Args:
        template_string: The template string to render.
        theme: The theme to use, either "light" or "dark". If None, uses the default theme.
        
    Returns:
        The rendered QSS string.
    """
    if theme is not None:
        default_template.set_theme(theme)
    
    return default_template.render_string(template_string)


def render_qss_file(template_path: str, theme: Optional[str] = None) -> str:
    """
    Render a QSS template file with the specified theme.
    
    Args:
        template_path: The path to the template file.
        theme: The theme to use, either "light" or "dark". If None, uses the default theme.
        
    Returns:
        The rendered QSS string.
    """
    if theme is not None:
        default_template.set_theme(theme)
    
    return default_template.render_file(template_path)


def render_package_qss(filename: str, theme: Optional[str] = None) -> str:
    """
    Render a QSS template file from the package's styles directory.
    
    Args:
        filename: The name of the template file in the styles directory.
        theme: The theme to use, either "light" or "dark". If None, uses the default theme.
        
    Returns:
        The rendered QSS string.
    """
    if theme is not None:
        default_template.set_theme(theme)
    
    return default_template.render_package_file(filename)