#!/usr/bin/env python3
"""
File Scanner Application - Main Entry Point

A comprehensive AI-powered file scanning application for detecting
potentially harmful content in files copied from smartphones.
"""

import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from PySide6.QtWidgets import QApplication, QMessageBox
from PySide6.QtCore import QDir
from gui.main_window import MainWindow
from core.config import ConfigManager


def check_dependencies():
    """Check if all required dependencies are available."""
    missing_deps = []
    
    try:
        import cv2
    except ImportError:
        missing_deps.append("opencv-python")
    
    try:
        import ultralytics
    except ImportError:
        missing_deps.append("ultralytics")
    
    try:
        import pytesseract
    except ImportError:
        missing_deps.append("pytesseract")
    
    try:
        import spacy
    except ImportError:
        missing_deps.append("spacy")
    
    try:
        import nudenet
    except ImportError:
        missing_deps.append("nudenet")
    
    if missing_deps:
        return False, missing_deps
    
    return True, []


def setup_application_dirs():
    """Create necessary application directories."""
    app_dirs = [
        "reports",
        "temp",
        "models",
        "logs"
    ]
    
    for dir_name in app_dirs:
        dir_path = Path(dir_name)
        dir_path.mkdir(exist_ok=True)


def main():
    """Main application entry point."""
    # Create QApplication
    app = QApplication(sys.argv)
    app.setApplicationName("File Scanner")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("FileScanner")
    
    # Set application icon and style
    app.setStyle("Fusion")
    
    # Check dependencies
    deps_ok, missing_deps = check_dependencies()
    if not deps_ok:
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle("Missing Dependencies")
        msg.setText("Some required dependencies are missing:")
        msg.setDetailedText("\n".join(f"- {dep}" for dep in missing_deps))
        msg.setInformativeText("Please install missing dependencies using:\npip install -r requirements.txt")
        msg.exec()
        return 1
    
    # Setup application directories
    setup_application_dirs()
    
    # Initialize configuration
    config_manager = ConfigManager()
    
    # Create and show main window
    try:
        main_window = MainWindow(config_manager)
        main_window.show()
        
        # Start event loop
        return app.exec()
        
    except Exception as e:
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle("Application Error")
        msg.setText(f"Failed to start application: {str(e)}")
        msg.exec()
        return 1


if __name__ == "__main__":
    sys.exit(main())