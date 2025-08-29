from setuptools import setup, find_packages

setup(
    name="file-scanner-app",
    version="1.0.0",
    description="AI-powered file scanning application with GUI",
    packages=find_packages(),
    install_requires=[
        "PySide6>=6.6.0",
        "ultralytics>=8.0.0",
        "opencv-python>=4.8.0",
        "torch>=2.0.0",
        "torchvision>=0.15.0",
        "nudenet>=2.0.9",
        "pytesseract>=0.3.10",
        "Pillow>=10.0.0",
        "spacy>=3.7.0",
        "transformers>=4.35.0",
        "reportlab>=4.0.0",
        "python-magic>=0.4.27",
        "tqdm>=4.66.0",
    ],
    python_requires=">=3.8",
)