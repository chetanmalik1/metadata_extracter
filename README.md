# 📸 Debian Image Metadata Analyzer

**Professional Image Metadata Extraction Tool**  
**Extract EXIF, GPS, Camera Info & Security Analysis**  
**Author: CHETAN MALIK** 

---

## 🚀 Quick Start

### Manual Installation:
# Clone repository
git clone https://github.com/chetanmalik1/metadata_extracter.git
cd metadata_extracter

# Run installation
chmod +x install_dependencies.sh
./install_dependencies.sh

# Start the tool
python3 app.py

**Open browser:** http://localhost:5000

---

## ✨ Features

### 🔍 **Complete Metadata Extraction**
- **Camera Information**: Make, Model, Serial Number
- **Lens Details**: Focal Length, Aperture, Lens Model
- **Exposure Settings**: Shutter Speed, ISO, Aperture
- **Date & Time**: Original creation, modification, digitization
- **Software Used**: Editing software, creator information
- **Image Properties**: Dimensions, DPI, Color Profile, Compression

### 🛡️ **Security Analysis**
- **Personal Information** identification (names, emails)
- **Timestamp Analysis** for forensic investigation
- **Serial Number Detection** for device identification
- **Privacy Risk Assessment** with recommendations

### 🌐 **Web Interface**
- **Drag & Drop** file upload
- **Real-time Preview** of images
- **Beautiful Dark Theme** with modern design
- **Responsive Layout** for all devices
- **Export Options**: JSON, Text, Screenshots


## 🛠️ Installation Guide

# 1. Install system dependencies
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
sudo apt install -y libjpeg-dev libtiff-dev libpng-dev libwebp-dev
sudo apt install -y zlib1g-dev libfreetype6-dev liblcms2-dev

# 2. Clone repository
git clone https://github.com/chetanmalik1/metadata_extracter.git
cd metadata_extracter

# 3. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 4. Install Python packages
pip3 install -r requirements.txt

# 5. Run the application
python app.py


## 📊 What You Get

### **File Information Panel**
- File name, size, and format
- MD5 and SHA256 hashes
- Creation and modification dates
- File permissions and ownership

### **Image Properties Panel**
- Dimensions and aspect ratio
- Color mode and bit depth
- DPI and compression information
- Animation properties (for GIFs)

### **Camera Information Panel**
- Camera make and model
- Lens specifications
- Exposure settings (shutter, aperture, ISO)
- Flash configuration
- White balance settings

### **GPS Data Panel** (If Available)
- Latitude and longitude coordinates
- Altitude and direction
- Google Maps and OpenStreetMap links
- GPS timestamp and date

### **Security Analysis Panel**
- Privacy risk assessment
- Personal information detection
- Recommendations for safe sharing
- Export options for reports

### **Complete EXIF Table**
- Every EXIF tag extracted
- Raw and formatted values
- Search and filter capabilities
- Export to JSON/CSV

---

## 🎯 Use Cases

### **Digital Forensics**
- Investigate image origins and authenticity
- Extract hidden metadata for evidence
- Analyze timestamps and locations
- Identify devices used for creation

### **Privacy & Security**
- Check what information you're sharing
- Remove sensitive metadata before posting

### **Photography Analysis**
- Study camera settings and techniques
- Analyze lens performance
- Compare exposure settings

### **OSINT & Investigations**
- Gather intelligence from public images
- Verify image authenticity
- Identify devices and software

### **Education & Research**
- Learn about digital image formats
- Study metadata standards
- Research privacy implications

---

## 🔧 Technical Details

### **Architecture**

metadata_extracter/
├── app.py                   # Flask web application
├── requirements.txt         # Python dependencies
├── install_dependencies.sh  # Automated installer
├── uploads/                 # Temporary upload storage
├── templates/               # HTML templates
│   └── index.html           # Main web interface
└── README.md                # This file


### **Dependencies**
- **Flask**: Web framework for Python
- **Pillow**: Python Imaging Library for image processing
- **System Libraries**: libjpeg, libtiff, libpng, libwebp

### **Performance**
- Processes images up to 50MB
- Supports concurrent uploads
- Real-time analysis and preview
- Efficient memory usage

---

## 🚨 Security & Privacy

### **Important:**
- This tool runs **locally** on your machine ( localhost:5000) 
- No data is sent to external servers
- Uploaded files are stored temporarily
- Automatic cleanup of uploaded files

### **Ethical Usage:**
- ✅ Analyze your own images for privacy check
- ✅ Educational and research purposes only (😭)
- ✅ Digital forensics with proper authorization
- ✅ Security auditing of your systems

- ❌ Don't analyze others' images without permission ( 🙏 )
- ❌ Don't violate privacy laws and regulations

### **Data Handling:**
- Uploads stored in `uploads/` directory
- Automatic cleanup on server restart
- Option to manually delete all files
- No persistent storage of analyzed data


## 🐛 Troubleshooting

### **Common Issues:**

**1. Pillow Installation Fails:**
# Reinstall system dependencies
sudo apt install --reinstall libjpeg-dev libtiff-dev libpng-dev
pip install --force-reinstall Pillow==10.0.0

**2. Port 5000 Already in Use:**
# Kill process using port 5000
sudo fuser -k 5000/tcp

# OR run on different port
python app.py --port 5001

**3. No EXIF Data Found:** ( IMP ) 
- Some images have metadata stripped
- PNG files have limited EXIF support
- Try with original camera JPEG files
- Check if image has been edited/re-saved

**4. File Upload Fails:**
- Check file size (max 50MB)
- Ensure it's a supported image format
- Check disk space in uploads directory
- Verify file permissions

### **Debug Mode:**
# Run with debug information
python app.py --debug

# Check server logs
tail -f server.log


## 📈 Advanced Usage

### **Command Line Interface:**
# Analyze single image
python -c "
from PIL import Image
from PIL.ExifTags import TAGS
img = Image.open('photo.jpg')
exif = img._getexif()
for tag_id, value in exif.items():
    tag = TAGS.get(tag_id, tag_id)
    if 'GPS' in str(tag) or 'Date' in str(tag):
        print(f'{tag}: {value}')
"

# Batch process directory
python batch_processor.py /path/to/images/

### **API Usage:**
python
import requests

## 🤝 Contributing

We welcome contributions! Here's how:

1. **Fork the repository**
2. **Create a feature branch:**
   git checkout -b feature/amazing-feature

3. **Make your changes**
4. **Test thoroughly**
5. **Submit a pull request**

### **Areas for Improvement:**
- Add support for RAW camera formats
- Implement metadata editing/removal
- Add Docker containerization
- Create mobile-responsive design
- Add more security analysis features
- Support for video file metadata
- Command-line interface (CLI)

### **Development Setup:**
```bash
# Clone repository
git clone https://github.com/chetanmalik1/metadata_extracter.git
cd metadata_extracter

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install development dependencies
pip3 install -r requirements-dev.txt

# Run tests
python3 -m pytest tests/

# Start development server
python3 app.py --debug

---

## 📄 License

```
MIT License

Copyright (c) 2024 CHETAN MALIK

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
## 🌟 Show Your Support

If this project helped you, please give it a star! ⭐

# Ways to support:
1. ⭐ Star the repository
2. 🔄 Share with friends and colleagues
3. 🐛 Report bugs and issues
4. 💡 Suggest new features
5. 🛠️ Contribute code or documentation


## 📚 Additional Resources

### **Learn About Metadata:**
- [EXIF Specification](https://www.exif.org/)
- [IPTC Photo Metadata Standard](https://iptc.org/standards/photo-metadata/)
- [GPS Exchange Format](https://www.topografix.com/gpx.asp)
- [Digital Image Forensics](https://www.sciencedirect.com/topics/computer-science/digital-image-forensics)

### **Related Tools:**
- **ExifTool** - Professional metadata editor
- **FOCA** - Document metadata analyzer
- **Metagoofil** - Metadata gathering tool
- **ImageMagick** - Image processing suite

### **Web Interface Features:**
- Dark theme with blue accents
- Drag-and-drop upload area
- Real-time image preview
- Collapsible sections
- Export buttons for reports
- Responsive design for mobile

### **Output Examples:**
- Formatted tables with color coding
- Google Maps links for GPS data
- Risk level indicators (High/Medium/Low)
- Copy-paste ready JSON output
- Downloadable reports

## 🔄 Updates & Version History

### **Version 1.0 (Current)**
- Initial release with full EXIF extraction
- GPS coordinate detection and mapping
- Security analysis with privacy warnings
- Web interface with drag-drop upload
- Support for all major image formats


---

## 📢 Final Note

**Remember:** Every photo tells a story through its metadata. Know what you're sharing!

**Built with ❤️ by CHETAN MALIK**   
**For privacy-conscious users on Debian based linux systems **


### **Quick Reference**

# Installation
./install.sh

# Running
python3 app.py

# Cleanup
rm -rf uploads/*

# Update
git pull && pip install -r requirements.txt --upgrade

# Help
python app.py --help

**Star ⭐ the repo if you find this useful!**

