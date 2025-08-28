"""
PyQt TDesign Resources
=====================

This package contains resources for the PyQt TDesign library.
"""

import os
import sys
from PyQt5.QtCore import QFile, QIODevice

# Try to import the compiled resources
try:
    from . import resources_rc
except ImportError:
    # If the compiled resources are not available, we need to compile them
    print("Warning: resources_rc.py not found. Icons may not be available.")
    
    # You can add code here to compile the resources at runtime if needed
    # For example:
    # import subprocess
    # subprocess.run(["pyrcc5", "resources.qrc", "-o", "resources_rc.py"])
    pass