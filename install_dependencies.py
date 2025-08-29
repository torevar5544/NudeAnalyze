#!/usr/bin/env python3
"""
Dependency installation script for File Scanner Application.

This script helps install all required dependencies and models.
Run this script before using the application for the first time.
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n{description}...")
    print(f"Running: {command}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print("✅ Success!")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        if e.stderr:
            print(f"Error details: {e.stderr}")
        return False


def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
    return True


def install_python_packages():
    """Install Python packages from requirements.txt."""
    print("\n" + "="*60)
    print("INSTALLING PYTHON PACKAGES")
    print("="*60)
    
    # Upgrade pip first
    if not run_command(f"{sys.executable} -m pip install --upgrade pip", 
                      "Upgrading pip"):
        return False
    
    # Install requirements
    if not run_command(f"{sys.executable} -m pip install -r requirements.txt", 
                      "Installing Python packages"):
        return False
    
    return True


def download_spacy_model():
    """Download spaCy language model."""
    print("\n" + "="*60)
    print("DOWNLOADING SPACY MODEL")
    print("="*60)
    
    return run_command(f"{sys.executable} -m spacy download en_core_web_sm",
                      "Downloading spaCy English model")


def check_system_dependencies():
    """Check for required system dependencies."""
    print("\n" + "="*60)
    print("CHECKING SYSTEM DEPENDENCIES")
    print("="*60)
    
    # Check for Tesseract
    try:
        result = subprocess.run(['tesseract', '--version'], 
                              capture_output=True, text=True)
        print("✅ Tesseract OCR is installed")
        print(f"Version: {result.stdout.split()[1] if result.stdout else 'Unknown'}")
    except FileNotFoundError:
        print("❌ Tesseract OCR is not installed!")
        print("\nPlease install Tesseract:")
        print("- Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
        print("- macOS: brew install tesseract")
        print("- Ubuntu/Debian: sudo apt-get install tesseract-ocr")
        return False
    
    return True


def create_directories():
    """Create necessary application directories."""
    print("\n" + "="*60)
    print("CREATING DIRECTORIES")
    print("="*60)
    
    directories = ["reports", "temp", "models", "logs"]
    
    for directory in directories:
        dir_path = Path(directory)
        dir_path.mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    return True


def test_imports():
    """Test that all critical imports work."""
    print("\n" + "="*60)
    print("TESTING IMPORTS")
    print("="*60)
    
    test_modules = [
        ("PySide6.QtWidgets", "PySide6 GUI framework"),
        ("ultralytics", "YOLO object detection"),
        ("cv2", "OpenCV computer vision"),
        ("pytesseract", "Tesseract OCR"),
        ("PIL", "Pillow image processing"),
        ("spacy", "spaCy NLP"),
        ("reportlab.platypus", "ReportLab PDF generation"),
        ("magic", "python-magic file type detection")
    ]
    
    all_good = True
    
    for module_name, description in test_modules:
        try:
            __import__(module_name)
            print(f"✅ {description}")
        except ImportError as e:
            print(f"❌ {description}: {e}")
            all_good = False
    
    # Test NudeNet separately as it might not be critical
    try:
        import nudenet
        print("✅ NudeNet NSFW detection")
    except ImportError:
        print("⚠️  NudeNet NSFW detection (optional - install with: pip install nudenet)")
    
    return all_good


def main():
    """Main installation process."""
    print("File Scanner Application - Dependency Installer")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Create directories
    if not create_directories():
        return 1
    
    # Install Python packages
    if not install_python_packages():
        print("\n❌ Failed to install Python packages!")
        return 1
    
    # Download spaCy model
    if not download_spacy_model():
        print("\n⚠️  Failed to download spaCy model. You can try manually:")
        print("python -m spacy download en_core_web_sm")
    
    # Check system dependencies
    if not check_system_dependencies():
        print("\n⚠️  Some system dependencies are missing.")
        print("The application may not work correctly without them.")
    
    # Test imports
    if not test_imports():
        print("\n❌ Some imports failed!")
        print("Please check the error messages above and install missing packages.")
        return 1
    
    print("\n" + "="*60)
    print("🎉 INSTALLATION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nYou can now run the application with:")
    print("python main.py")
    print("\nFor help and documentation, see README.md")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())