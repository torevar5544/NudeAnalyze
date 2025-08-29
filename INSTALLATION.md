# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (optional, for cloning)

## System Dependencies

### Tesseract OCR

**Windows:**
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer and follow instructions
3. Add Tesseract to your PATH environment variable

**macOS:**
```bash
brew install tesseract
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**CentOS/RHEL:**
```bash
sudo yum install tesseract
```

### libmagic (for file type detection)

**Windows:**
```bash
pip install python-magic-bin
```

**macOS:**
```bash
brew install libmagic
```

**Ubuntu/Debian:**
```bash
sudo apt-get install libmagic1
```

## Python Dependencies

### Automated Installation

Run the automated installer:
```bash
python install_dependencies.py
```

This script will:
- Check Python version compatibility
- Install all required Python packages
- Download necessary AI models
- Create required directories
- Test all imports

### Manual Installation

If you prefer manual installation:

1. **Install Python packages:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Download spaCy model:**
   ```bash
   python -m spacy download en_core_web_sm
   ```

3. **Create directories:**
   ```bash
   mkdir reports temp models logs
   ```

## GPU Support (Optional)

For faster AI inference, install GPU-enabled PyTorch:

**NVIDIA GPU (CUDA):**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

**AMD GPU (ROCm):**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/rocm5.4.2
```

**Apple Silicon (MPS):**
PyTorch with MPS support is included in the default installation.

## Verification

Test the installation:
```bash
python -c "
import cv2, ultralytics, pytesseract, spacy, reportlab
from PySide6.QtWidgets import QApplication
print('✅ All dependencies installed successfully!')
"
```

## Running the Application

```bash
python main.py
```

## Troubleshooting

### Common Issues

**ImportError: No module named 'cv2'**
- Solution: `pip install opencv-python`

**TesseractNotFoundError**
- Ensure Tesseract is installed and in PATH
- Windows: Add Tesseract installation directory to PATH

**YOLO model download fails**
- Check internet connection
- Models are downloaded automatically on first use

**spaCy model not found**
- Run: `python -m spacy download en_core_web_sm`

**Qt platform plugin issues**
- Install additional Qt dependencies: `pip install PySide6[all]`

### Performance Optimization

1. **Use GPU acceleration** if available
2. **Adjust batch sizes** in detection modules for your hardware
3. **Limit concurrent threads** in file scanner based on CPU cores
4. **Use SSD storage** for better I/O performance

### Memory Usage

The application can be memory-intensive with large datasets:
- Monitor RAM usage during scans
- Consider processing files in smaller batches
- Close other applications during large scans

## Security Considerations

- Run the application with appropriate user permissions
- Be cautious when scanning files from untrusted sources
- Review threat detection results manually
- Keep AI models updated for best detection accuracy

## Support

For issues and questions:
1. Check this installation guide
2. Review error messages in the application logs
3. Ensure all system dependencies are properly installed
4. Verify Python package versions match requirements.txt