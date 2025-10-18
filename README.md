# 🎨 SMU 2024 Presentation Template Converter

A web-based tool that automatically converts PowerPoint presentations to match the SMU 2024 master template format.

## ✨ Features

- 📤 **Drag & Drop Upload** - Easy file upload interface
- 🔄 **Batch Conversion** - Convert multiple presentations at once
- 🖼️ **Smart Image Handling** - Automatically centers and scales images to fit perfectly
- 📝 **Content Preservation** - Maintains all text, formatting, and structure
- 🎯 **Template Compliance** - Ensures all slides match SMU 2024 standards
- 📦 **ZIP Download** - Download all converted files at once
- 🚀 **Fast Processing** - Converts presentations in seconds

## 🎯 What It Does

The converter:
1. Extracts content from your source presentations
2. Applies the SMU 2024 master template
3. Preserves all text, images, and formatting
4. Ensures proper layout and styling
5. Removes unwanted placeholder boxes
6. Centers and scales images to fit perfectly within slides
7. Filters out module numbers and professor names from titles

## 🖼️ Image Handling

The tool intelligently handles images:
- **Maintains aspect ratio** - No distortion
- **Prevents overflow** - Images never extend beyond slide boundaries
- **Perfect centering** - All images are horizontally centered
- **Optimal sizing** - Maximum size while respecting margins
- **Smart scaling** - Scales by width or height depending on image dimensions

### Technical Specifications:
- Slide Size: 13.33" × 7.50" (16:9 aspect ratio)
- Max Image Width: 11.0"
- Max Image Height: 5.5"
- Side Margins: 1.17" minimum
- Top Margin: 1.5" (for title)
- Bottom Margin: 0.5" minimum

## 🚀 Live Demo

**Deployed Application:** [Your Railway Link Here]

## 📋 Requirements

- Python 3.11+
- Flask 3.0.0
- python-pptx 0.6.23
- Werkzeug 3.0.1
- Gunicorn 21.2.0 (for production)

## 🛠️ Local Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/smu-presentation-converter.git
cd smu-presentation-converter
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python app.py
```

### 4. Open in browser
Navigate to: `http://localhost:8888`

## 🌐 Deployment

See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for detailed step-by-step instructions on deploying to Railway.

### Quick Deploy to Railway:
1. Fork this repository
2. Create a Railway account
3. Connect your GitHub repository
4. Click "Deploy"
5. Generate a domain

That's it! Your app will be live in minutes.

## 📁 Project Structure

```
smu-presentation-converter/
├── app.py                          # Flask web application
├── converter.py                    # Core conversion logic
├── requirements.txt                # Python dependencies
├── Procfile                        # Railway deployment config
├── runtime.txt                     # Python version specification
├── SMU 2024 template final .pptx  # Master template file
├── templates/
│   └── index.html                 # Web interface
├── static/
│   ├── css/
│   │   └── style.css             # Styling
│   └── js/
│       └── app.js                # Frontend logic
├── uploads/                       # Temporary upload storage
└── outputs/                       # Converted file storage
```

## 🎓 Usage

### Web Interface:
1. Open the application in your browser
2. Drag and drop PowerPoint files or click to browse
3. Click "Convert Presentations"
4. Wait for conversion to complete
5. Download individual files or all as ZIP

### Command Line:
```bash
python convert_presentations.py
```
This will convert all `.pptx` files in the current directory.

## 🔧 Configuration

The converter uses:
- **Layout 3** for title slides (CENTER_TITLE placeholder)
- **Layout 22** for content slides (TITLE and CONTENT placeholders)
- Automatic title filtering (removes "Module X" patterns and professor names)
- Smart placeholder removal (keeps titles, removes body placeholders)

## 📊 Conversion Process

1. **Upload** - Files are uploaded to temporary storage
2. **Extract** - Content is extracted from source slides
3. **Apply Template** - SMU 2024 template is applied
4. **Process Images** - Images are scaled and centered
5. **Clean Up** - Unwanted placeholders are removed
6. **Save** - Converted files are saved with "SMU_Template_" prefix

## ✅ Features Implemented

- ✅ Smart title extraction from any text shape
- ✅ Image extraction and centered positioning
- ✅ Aspect ratio preservation
- ✅ Overflow prevention
- ✅ Removal of unwanted placeholder boxes
- ✅ Title text filtering (removes module numbers and professor names)
- ✅ Batch conversion support
- ✅ Session-based file management
- ✅ ZIP download for multiple files
- ✅ Detailed error logging
- ✅ Cache-busting for UI updates
- ✅ Responsive web interface

## 🐛 Known Limitations

- Maximum file size: 100MB per file
- Supported formats: .pptx and .ppt
- Complex animations may not be preserved
- Custom fonts may be replaced with template fonts

## 🤝 Contributing

This is a course project. If you'd like to suggest improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

This project is created for educational purposes as part of SMU coursework.

## 👨‍💻 Author

Created with ❤️ by [Your Name]
Powered by NinjaTech AI

## 🙏 Acknowledgments

- SMU for the 2024 master template
- Flask framework
- python-pptx library
- Railway for hosting

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Contact: [Your Email]

---

**Note:** This tool is designed specifically for SMU 2024 template conversion. For other templates, modifications to the code may be required.