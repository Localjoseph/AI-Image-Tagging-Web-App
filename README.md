# AI Image Tagging Studio 🖼️

An intelligent image tagging and object detection system that uses YOLOv8 and Tesseract OCR to automatically tag and categorize images. Built with Streamlit, PyTorch, and MongoDB.

## ✨ Features

- **Object Detection**: Uses YOLOv8 for accurate object detection in images
- **Text Recognition**: Integrates Tesseract OCR to detect text and specific entities like school names
- **Duplicate Prevention**: Automatically detects and prevents duplicate image uploads using perceptual hashing
- **MongoDB Integration**: Efficiently stores and retrieves image metadata and file paths
- **Advanced Search**: Search for images using descriptive tags or specific objects
- **Responsive UI**: Modern, user-friendly interface with responsive design
- **Tag Management**: Easy-to-use tag system with visual feedback

## 🚀 Prerequisites

- Python 3.8+
- MongoDB server running locally
- Tesseract OCR installed on your system
- pip (Python package manager)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Localjoseph/AI-Image-Tagging-Web-App.git
   cd AI-Image-Tagging-Web-App
   ```

2. **Set up a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Tesseract OCR**
   - **macOS**: `brew install tesseract`
   - **Ubuntu/Debian**: `sudo apt install tesseract-ocr`
   - **Windows**: Download installer from [Tesseract GitHub](https://github.com/UB-Mannheim/tesseract/wiki)

4. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   The requirements include:
   - streamlit
   - torch
   - torchvision
   - pymongo
   - pillow
   - numpy
   - opencv-python
   - pytesseract
   - ultralytics (YOLOv8)

## 🚀 Usage

1. **Start MongoDB**
   Make sure MongoDB is running locally on the default port (27017)

2. **Run the application**
   ```bash
   streamlit run app.py
   ```

3. **Access the web interface**
   Open your web browser and navigate to `http://localhost:8501`

### Features in Action:

- **Upload Images**: Drag and drop or select images to upload
- **Automatic Tagging**: The system will automatically detect objects and text in your images
- **Search**: Use the search bar to find images by tags
- **Download**: Download processed images with detection boxes and labels

### Special Features:
- **EMSI Detection**: The system is trained to recognize EMSI (Ecole Marocaine des Sciences de l'Ingénieur) in images
- **Duplicate Prevention**: The system prevents duplicate uploads using perceptual hashing

## 📁 Project Structure

```
.
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── imagenet_classes.json  # Contains the ImageNet class labels
├── images/                # Directory where uploaded images are stored
├── download_imagenet_classes.py  # Script to download ImageNet class labels
└── cleanup_db.py          # Utility to clean up the database
```

## 🔧 Dependencies

- **Core**:
  - Python 3.8+
  - MongoDB
  - Tesseract OCR

- **Python Packages**:
  - streamlit
  - torch & torchvision
  - pymongo
  - pillow
  - numpy
  - opencv-python
  - pytesseract
  - ultralytics (YOLOv8)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- YOLOv8 by Ultralytics for object detection
- Tesseract OCR for text recognition
- Streamlit for the web interface

---

<p align="center">
  youssef el hanafi
</p>


