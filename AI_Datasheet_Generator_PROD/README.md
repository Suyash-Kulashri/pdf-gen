# 📄 AI Vision Datasheet Generator

**Professional AI-powered tool for generating technical datasheets with intelligent image placement**

---

## 🎯 Overview

This application uses advanced AI (OpenAI GPT-4o Vision + Google Gemini Pro) to analyze reference PDFs and automatically generate new, professionally-formatted datasheets for similar products. It intelligently extracts text, images, and formatting from reference documents and applies them to new product specifications.

### ✨ Key Features

- **🤖 Hybrid AI Approach**: Combines GPT-4o Vision (image analysis) with Gemini Pro (text generation)
- **🖼️ Smart Image Management**: Manual positioning with support for multiple images per section
- **📊 Professional Styling**: Blue accented headers, formatted tables, two-column layouts
- **🎨 Customizable Branding**: Company name, product series, header images
- **📐 Structure Preservation**: Maintains original PDF layout and section organization
- **✏️ Manual Control**: Full control over image placement and captions

---

## 📦 What's Included

```
AI_Datasheet_Generator_PROD/
├── app2.py                          # Main Streamlit application (4,974 lines)
├── manual_positioning.py            # Image positioning module (410 lines)
├── requirements.txt                 # Python dependencies
├── blue_geometric_header.png        # Default header image
├── .env.example                     # Environment variables template
├── README.md                        # This file
├── PROJECT_STATUS.md                # Detailed project documentation
├── TROUBLESHOOTING_IMAGES.md        # Troubleshooting guide
└── MULTIPLE_IMAGES_GUIDE.md         # Multiple images feature guide
```

---

## 🚀 Quick Start

### 1️⃣ **Install Dependencies**

```bash
# Navigate to project directory
cd AI_Datasheet_Generator_PROD

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 2️⃣ **Configure API Keys**

```bash
# Copy the template
cp .env.example .env

# Edit .env and add your API keys
# OPENAI_API_KEY=your_openai_key_here
# GEMINI_API_KEY=your_gemini_key_here
```

**Get API Keys:**
- OpenAI: https://platform.openai.com/api-keys
- Google Gemini: https://makersuite.google.com/app/apikey

### 3️⃣ **Run the Application**

```bash
streamlit run app2.py
```

The app will open in your browser at `http://localhost:8501`

---

## 💡 How to Use

### **Step 1: Upload Reference PDF**
- Upload a product datasheet PDF (e.g., LCM300_datasheet.pdf)
- The app extracts text, images, and structure

### **Step 2: Enter Target Model**
- Type the new product name (e.g., "LCM900")
- Click **"1. Generate AI Content"**
- AI generates markdown content with image placeholders

### **Step 3: Manual Image Positioning** ⭐ NEW
- Go to **"🎯 Manual Positioning"** tab
- See all sections from your content
- For each section:
  - **Single Image**: Use dropdown to select
  - **Multiple Images**: Check "Select multiple images" box
- Click **"Apply"** after each selection
- Click **"💾 Save & Update Content"**

### **Step 4: Build & Download PDF**
- Click **"📄 Build PDF Now"**
- Download your professional datasheet!

---

## 🎨 Features Deep Dive

### **1. Hybrid AI System**

| Component | Model | Purpose | Cost |
|-----------|-------|---------|------|
| Vision Analysis | GPT-4o | Analyze images, extract specs | $0.005/1K tokens |
| Text Generation | Gemini Pro 1.5 | Generate content (2M context) | $0.001/1K tokens |

**Total Cost:** ~$0.10-0.20 per datasheet

### **2. Image Positioning Options**

#### **Single Image Mode:**
- Select one image per section
- Use dropdown selector
- Click "Apply" to assign

#### **Multiple Images Mode:** ⭐ NEW
- Check "Select multiple images"
- Select 2+ images from multiselect
- Preview thumbnails in order
- All images appear after section in PDF

**Use Cases:**
- Product views (front, side, top, bottom)
- Technical diagrams (pinout + schematic)
- Performance graphs (efficiency, load, temperature)

### **3. Professional PDF Styling**

- **Blue Accented Headers**: Product branding
- **Formatted Tables**: Specifications, ratings
- **Two-Column Layout**: AT A GLANCE sections
- **Custom Fonts**: Helvetica-Bold for headers
- **Page Numbers**: Alternating left/right
- **Company Footer**: Branding and contact info

### **4. Advanced Controls**

**Sidebar Settings:**
- Image filters (min size, dimensions)
- Branding customization
- Header image selection
- Generation methods
- AI placement options

**Edit Tab:**
- Text content editing
- Image caption customization
- Image exclusion checkboxes
- Label management

---

## 🛠️ Technical Stack

### **Core Technologies:**

- **Streamlit**: Web application framework
- **OpenAI API**: GPT-4o Vision for image analysis
- **Google Gemini API**: Pro 1.5 for text generation
- **ReportLab**: Professional PDF generation
- **PyMuPDF (fitz)**: PDF rendering and extraction
- **PyPDF2**: PDF text extraction
- **pdf2docx**: Image extraction from PDFs
- **Pillow (PIL)**: Image processing

### **Architecture:**

```
┌─────────────────────────────────────────────┐
│           User Interface (Streamlit)         │
└─────────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
┌───────▼────────┐    ┌────────▼──────────┐
│  Image Extract  │    │   Text Extract    │
│  (PyMuPDF)     │    │   (PyPDF2)        │
└───────┬────────┘    └────────┬──────────┘
        │                       │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │   AI Content Gen      │
        │  (GPT-4o + Gemini)    │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │  Manual Positioning   │
        │  (manual_positioning) │
        └───────────┬───────────┘
                    │
        ┌───────────▼───────────┐
        │   PDF Builder         │
        │   (ReportLab)         │
        └───────────────────────┘
```

---

## 📊 System Requirements

### **Minimum:**
- Python 3.8+
- 4GB RAM
- 500MB disk space
- Internet connection (for API calls)

### **Recommended:**
- Python 3.10+
- 8GB RAM
- 1GB disk space
- Stable internet connection

---

## 💰 Cost Estimate

### **Per Datasheet Generation:**

| Task | Tokens | Cost |
|------|--------|------|
| Image Analysis (GPT-4o) | ~5,000 | $0.05 |
| Text Generation (Gemini) | ~10,000 | $0.01 |
| **Total** | | **~$0.06-0.20** |

**Monthly Estimates:**
- 10 datasheets: ~$2
- 50 datasheets: ~$10
- 100 datasheets: ~$20

---

## 🔧 Troubleshooting

### **Images Not Appearing?**
- Check if images are excluded in sidebar
- Verify image tags in "Debug: View Generated Image Tags"
- See `TROUBLESHOOTING_IMAGES.md` for detailed guide

### **API Errors?**
- Verify API keys in `.env` file
- Check API quotas and billing
- Ensure internet connection is stable

### **PDF Formatting Issues?**
- Check "AT A GLANCE" detection
- Verify source PDF structure
- Try different PDF building methods in sidebar

### **Slow Generation?**
- Disable "Iterative Quality-Gated" mode
- Use standard generation (10x faster)
- Reduce image count

---

## 📚 Documentation

### **Included Guides:**

1. **PROJECT_STATUS.md** - Complete project overview and file status
2. **TROUBLESHOOTING_IMAGES.md** - Image positioning troubleshooting
3. **MULTIPLE_IMAGES_GUIDE.md** - Multiple images feature guide

### **Code Structure:**

- **app2.py** (4,974 lines):
  - Main Streamlit UI
  - PDF extraction functions
  - AI content generation
  - LCMStylePDFBuilder class
  - PDF building and styling

- **manual_positioning.py** (410 lines):
  - ManualImagePositioning class
  - Section parsing
  - Image selection UI
  - Markdown rebuilding

---

## 🎯 Workflow Example

### **Input:**
- Reference PDF: `LCM300_datasheet.pdf` (7 pages)
- Target Model: `LCM900`

### **Process:**
1. Extract text and 8 images from PDF
2. AI analyzes images (dimensions, specs, diagrams)
3. AI generates content (preserves structure, scales specs)
4. User assigns images manually:
   - FEATURES: Image 1
   - ELECTRICAL SPECS: Images 2, 3, 4
   - MECHANICAL SPECS: Images 5, 6
5. Build PDF with professional styling

### **Output:**
- `lcm900_datasheet.pdf` (7 pages)
- Professional formatting
- Correct image placement
- Scaled specifications
- Company branding

**Time:** ~2-3 minutes (including manual positioning)

---

## ⚙️ Advanced Configuration

### **Branding Customization:**

In sidebar settings:
- Product Series: "ARTESYN", "ADVANCED ENERGY", etc.
- Company Name: Your company name
- Header Image: Select from extracted images

### **Image Filters:**

Control which images are extracted:
- Minimum width (default: 150px)
- Minimum height (default: 150px)
- Minimum file size (default: 15KB)

### **Generation Methods:**

- **Standard**: Fast, reliable (recommended)
- **Iterative**: Slow, quality-gated (experimental)
- **AI Placement**: Automatic image positioning
- **Manual Placement**: Full user control

---

## 🔐 Security & Privacy

- API keys stored in `.env` (not committed to git)
- No data stored on external servers
- All processing happens locally
- PDFs not uploaded to cloud
- Only API calls: OpenAI and Google

---

## 📞 Support

### **Common Issues:**

1. **Module not found**: Run `pip install -r requirements.txt`
2. **API key error**: Check `.env` file format
3. **Streamlit not running**: Verify installation with `streamlit --version`
4. **Images missing**: See `TROUBLESHOOTING_IMAGES.md`

### **For Help:**

- Check `PROJECT_STATUS.md` for file overview
- See `TROUBLESHOOTING_IMAGES.md` for image issues
- Read `MULTIPLE_IMAGES_GUIDE.md` for feature usage

---

## 📈 Version History

### **v2.0** (Current - October 2025)
- ✅ Multiple images per section
- ✅ Pure Streamlit interface
- ✅ Excluded image warnings
- ✅ Debug panel for image tags
- ✅ Reset sections functionality

### **v1.0** (Initial Release)
- ✅ Hybrid AI generation (GPT-4o + Gemini)
- ✅ Professional PDF styling
- ✅ Manual image positioning
- ✅ Caption editing
- ✅ AT A GLANCE detection

---

## 🎉 Key Achievements

- ✅ **2-file architecture**: Simple, maintainable codebase
- ✅ **Multiple images**: Advanced feature for complex datasheets
- ✅ **Professional output**: Publication-ready PDFs
- ✅ **Cost-effective**: ~$0.10 per datasheet
- ✅ **Fast generation**: 2-3 minutes per datasheet
- ✅ **User-friendly**: Intuitive Streamlit interface

---

## 📄 License

This is proprietary software developed for internal use.

---

## 👨‍💻 Developer Notes

### **Key Files:**
- `app2.py` - Main application entry point
- `manual_positioning.py` - Image positioning module

### **Session State Variables:**
- `pdf_text`: Extracted text from source PDF
- `extracted_images`: List of image dictionaries
- `markdown_content`: AI-generated markdown
- `content_sections`: Parsed sections with image assignments
- `edited_captions`: Custom captions dictionary
- `excluded_images`: Set of excluded image filenames

### **Important Classes:**
- `LCMStylePDFBuilder`: Professional PDF generation
- `ManualImagePositioning`: Image selection interface

---

**Built with ❤️ using AI and Streamlit**

**Last Updated:** October 29, 2025  
**Version:** 2.0  
**Status:** Production Ready ✅

