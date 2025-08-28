"""
Compile resources for PyQt TDesign.
"""

import os
import subprocess
import sys

def compile_resources():
    """Compile the resources.qrc file to resources_rc.py."""
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the resources.qrc file
    qrc_file = os.path.join(script_dir, 'pyqt_tdesign', 'resources', 'resources.qrc')
    
    # Path to the output resources_rc.py file
    output_file = os.path.join(script_dir, 'pyqt_tdesign', 'resources', 'resources_rc.py')
    
    # Check if pyrcc5 is available
    try:
        # Compile the resources
        subprocess.run(['pyrcc5', qrc_file, '-o', output_file], check=True)
        print(f"Resources compiled successfully to {output_file}")
    except FileNotFoundError:
        print("Error: pyrcc5 not found. Make sure PyQt5 is installed and pyrcc5 is in your PATH.")
        return False
    except subprocess.CalledProcessError as e:
        print(f"Error compiling resources: {e}")
        return False
    
    return True

if __name__ == '__main__':
    compile_resources()