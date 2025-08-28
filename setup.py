from setuptools import setup, find_packages

setup(
    name="pyqt_tdesign",
    version="0.1.0",
    description="PyQt TDesign Style Library",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    package_data={
        "pyqt_tdesign": ["styles/*.qss"],
    },
    install_requires=[
        "PyQt5>=5.15.0",  # 或者 PyQt6
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.6",
)