# 📄 AI Datasheet Generator V3.0

**Advanced Energy Datasheet Generator** - Automated datasheet creation using AI Vision and LLM technology.

---

## ✨ **What's New in V3.0**

### 🔧 **Fixed: Safety & Compliance Duplication**
- **Problem:** Safety & Compliance sections were appearing in BOTH the main content AND the AT A GLANCE box
- **Solution:** Enhanced detection to skip ALL formats of Safety/Compliance sections when AT A GLANCE layout is detected
- **Result:** Clean, professional layout matching reference datasheets (LCM600, lcm400)

### 🎯 **Key Improvements:**
- ✅ Detects section headers (`## SAFETY`, `## COMPLIANCE`)
- ✅ Detects non-header formats (`Compliance`, `**Safety**`)
- ✅ Keyword-based detection (EMI, UL, CSA, RoHS, TUV, IEC, etc.)
- ✅ Smart section skipping until next valid section
- ✅ AT A GLANCE box now reliably stays on page 1

---

## 🚀 **Features**

### **AI-Powered Content Generation**
- 🤖 **Hybrid AI Approach:**
  - **GPT-4o Vision** - Image analysis and technical diagram understanding
  - **Google Gemini Pro 1.5** - Text generation with large context window
- 📝 Intelligent content adaptation for target model names
- 🎯 Preserves source structure and specifications

### **Wizard-Based Image Positioning**
- 🧙 **Step-by-Step Workflow:**
  1. **Select Header Image** - Choose main product image
  2. **Exclude Unwanted Images** - Filter out irrelevant images
  3. **Assign Images to Sections** - Visual grid for easy assignment
  4. **Review & Build** - Final review before PDF generation
- 🖼️ Visual image thumbnails for easy identification
- ➕ Multiple images per section support
- 🎨 User-friendly interface with progress tracking

### **Professional PDF Generation**
- 📄 **LCM-Style Formatting:**
  - Two-column AT A GLANCE layout (when detected)
  - Branded headers with product images
  - Blue accent bars and professional styling
  - Styled tables with alternating rows
  - Page numbers alternating left/right
- 🎨 Customizable branding (product series, company name)
- 📊 Automatic table detection and formatting
- 🖼️ Smart image placement based on user assignments

### **Advanced Extraction**
- 📑 Text extraction from reference PDFs
- 🖼️ Image extraction with size filtering
- 📐 Automatic layout detection (AT A GLANCE vs DATA SHEET)
- 🔍 Structure preservation from source documents

---

## 📋 **Requirements**

### **Python Packages**
```txt
streamlit>=1.28.0
python-dotenv>=1.0.0
PyPDF2>=3.0.0
pdf2docx>=0.5.6
Pillow>=10.0.0
reportlab>=4.0.0
openai>=1.3.0
google-generativeai>=0.3.0
PyMuPDF>=1.23.0
python-docx>=1.0.0
matplotlib>=3.5.0
pdf2image>=1.16.0
```

### **API Keys Required**
- OpenAI API Key (for GPT-4o Vision)
- Google Gemini API Key (for Gemini Pro 1.5)

---

## ⚙️ **Setup Instructions**

### **1. Install Dependencies**
```bash
pip install -r requirements.txt
```

### **2. Configure API Keys**

Create a `.env` file in the project directory:
```bash
OPENAI_API_KEY=your_openai_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

**Alternative:** Use Streamlit's sidebar to enter API keys during runtime.

### **3. Run the Application**
```bash
streamlit run app2.py
```

The app will open in your default browser at `http://localhost:8501`

---

## 📖 **How to Use**

### **Step 1: Upload Reference PDF**
1. Click "Browse files" or drag-and-drop your reference datasheet PDF
2. Wait for extraction to complete (text + images)

### **Step 2: Configure Settings** (Sidebar)
- **API Keys:** Enter OpenAI and Gemini API keys (if not in `.env`)
- **Image Filters:** Adjust min width/height/size to filter extracted images
- **Branding:** Customize product series and company name

### **Step 3: Generate AI Content**
1. Enter the target model name (e.g., "LCM900")
2. Click "🚀 Generate AI Content"
3. Wait for AI to analyze images and generate markdown content

### **Step 4: Manual Image Positioning** (Wizard)

#### **4.1 Select Header Image**
- View all extracted images in a grid
- Click on the image you want as the header/hero image
- This image appears on the first page banner

#### **4.2 Exclude Unwanted Images**
- Review all extracted images
- Click "Toggle Exclusion" on images you don't want in the PDF
- Header image is protected (cannot be excluded)
- Use "Include All" or "Exclude All" for bulk actions

#### **4.3 Assign Images to Sections**
- Navigate through content sections one by one
- Click images to add them to the current section
- You can add multiple images per section
- Click "Remove" to unassign an image
- Use "Skip Section" if no images needed
- Use "Previous Section" to go back

#### **4.4 Review & Build PDF**
- Review all image assignments
- See thumbnails of assigned images per section
- Click "Build PDF Now" to generate the final PDF

### **Step 5: Download**
- Click "⬇️ Download [filename].pdf"
- Your professional datasheet is ready!

---

## 🎯 **Use Cases**

### **Primary Use Case: Model Variations**
Generate datasheets for product variations from a reference datasheet:
- **Input:** LCM300 reference PDF
- **Output:** LCM600, LCM900, LCM1200 datasheets
- **Benefit:** Consistent formatting, automatic spec scaling

### **Secondary Use Case: Format Standardization**
Convert legacy datasheets to modern format:
- Standardized AT A GLANCE layout
- Professional styling and branding
- Consistent table formatting

---

## 📁 **Project Structure**

```
AI_Datasheet_Generator_V3/
├── app2.py                      # Main Streamlit application
├── wizard_positioning.py        # Wizard UI for image positioning
├── blue_geometric_header.png    # Header image for last page
├── requirements.txt             # Python dependencies
├── .env                         # API keys (create this)
└── README.md                    # This file
```

---

## 🔧 **Key Components**

### **app2.py**
Main application file containing:
- PDF extraction logic
- AI content generation (GPT-4o + Gemini)
- PDF builder with LCM-style formatting
- Session state management
- Streamlit UI

### **wizard_positioning.py**
Wizard interface for manual image positioning:
- Step-by-step image assignment workflow
- Visual image grids with thumbnails
- Header image selection
- Image exclusion controls
- Section-wise image assignment

### **blue_geometric_header.png**
Header image used on the "About" page (last page) of generated PDFs.

---

## ⚡ **Performance Tips**

1. **Image Filters:** Increase min dimensions to reduce extracted images (faster processing)
2. **API Keys:** Use `.env` file to avoid re-entering keys
3. **Session State:** Don't refresh the browser unnecessarily (preserves progress)
4. **Batch Processing:** Generate content once, experiment with manual positioning multiple times

---

## 🐛 **Troubleshooting**

### **Issue: AT A GLANCE box pushed to page 2**
**Solution:** V3.0 fixes this by skipping duplicate Safety/Compliance sections

### **Issue: Images not appearing in PDF**
**Possible Causes:**
- Image excluded in Step 4.2
- Image not assigned to any section in Step 4.3
- Header image (automatically placed, no manual assignment needed)

**Solution:** Review exclusion and assignment steps

### **Issue: API errors**
**Possible Causes:**
- Invalid API keys
- Insufficient API credits
- Network connectivity

**Solution:** 
- Check API keys in `.env` or sidebar
- Verify OpenAI/Google Cloud account has credits
- Check internet connection

### **Issue: PDF styling missing**
**Cause:** Using old PDF generation logic

**Solution:** V3.0 uses `LCMStylePDFBuilder` for all PDFs - ensure you're using the latest version

---

## 🎨 **Customization**

### **Branding**
Edit in sidebar or modify defaults in `app2.py`:
```python
branding_settings = {
    'product_series': 'ARTESYN',
    'company_name': 'Advanced Energy Industries, Inc.'
}
```

### **Styling**
Modify `LCMStylePDFBuilder` class in `app2.py`:
- Colors: `colors.HexColor("#0066B3")`
- Fonts: `Helvetica-Bold`, `Helvetica`
- Spacing: `spaceBefore`, `spaceAfter`
- Table styles: `TableStyle` configurations

### **AT A GLANCE Fields**
Customize in sidebar or modify:
```python
glance_fields = {
    'field1_label': 'Total Power',
    'field1_unit': 'W',
    'field2_label': 'Input Voltage',
    'field2_value': '85 to 264 VAC',
    'field3_label': '# of Outputs',
    'field3_value': 'Single'
}
```

---

## 📊 **Version History**

### **V3.0** (October 29, 2025)
- 🔧 **Fixed:** Safety & Compliance duplication on first page
- ✅ Enhanced detection for all format variations
- ✅ Keyword-based content identification
- ✅ AT A GLANCE box now reliably stays on page 1
- ✅ Matches reference datasheet format (LCM600, lcm400)

### **V2.0**
- 🧙 Wizard-based image positioning UI
- 🖼️ Visual image grids with thumbnails
- ➕ Multiple images per section
- 🎨 Enhanced user experience
- 🔧 Fixed blue header path issue

### **V1.0**
- 🤖 Hybrid AI approach (GPT-4o + Gemini)
- 📄 LCM-style PDF generation
- 🖼️ Manual image positioning
- 📊 Table detection and formatting

---

## 🎯 **Production Ready**

This V3.0 package is **production-ready** and includes:
- ✅ All essential working files
- ✅ Enhanced Safety/Compliance handling
- ✅ Wizard-based UI for ease of use
- ✅ Professional PDF styling
- ✅ Comprehensive documentation

---

## 📧 **Support**

For issues or questions, refer to:
- This README for setup and usage instructions
- Code comments in `app2.py` and `wizard_positioning.py`
- Streamlit documentation: https://docs.streamlit.io

---

## 📝 **License**

Internal use only - Advanced Energy Industries, Inc.

---

**Generated PDFs are ready for production use with 1000+ datasheets.**

Enjoy creating professional datasheets! 🎉

