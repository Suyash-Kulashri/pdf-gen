# 🔍 Troubleshooting Missing Images

## Why Some Images Don't Appear in PDF

### **1. Image is Excluded ⛔**

**Problem:** You assigned an image, but it's marked as "EXCLUDED" in the sidebar settings.

**How to Check:**
- Look in the "Available Images" panel (right side)
- Images marked "⛔ (EXCLUDED)" will show warning message
- These images are skipped even if you assign them

**Solution:**
- Go to sidebar → "Image Management"
- Find the excluded image checkbox
- **Uncheck** the box to include it
- Go back to manual positioning
- Reassign the image
- Click "Build PDF Now"

---

### **2. Image Tag Format Issue**

**Problem:** The PDF builder looks for exact format: `[IMAGE: filename.png, caption: "text"]`

**How to Check:**
- Click "🔍 Debug: View Generated Image Tags" expander
- Compare your tags with working ones
- Check for spacing, quotes, commas

**Correct Format:**
```
[IMAGE: predicted_image_1.png, caption: "Figure 1"]
```

**Incorrect Formats:**
```
[IMAGE:predicted_image_1.png, caption:"Figure 1"]  ❌ No space after colon
[IMAGE: predicted_image_1.png caption: "Figure 1"]  ❌ Missing comma
[IMAGE: predicted_image_1.png, caption: 'Figure 1']  ❌ Single quotes
```

---

### **3. Image File Not Found**

**Problem:** The filename in the tag doesn't match the actual image filename.

**How to Check:**
- Look at "Available Images" panel
- Note the exact filename (e.g., `predicted_image_3.png`)
- Check if your tag uses the EXACT same filename

**Solution:**
- Use the dropdown selector (it uses correct filenames automatically)
- Don't manually type filenames

---

### **4. Image Position in Wrong Section**

**Problem:** Image tag is inserted but in a section that gets filtered out.

**How to Check:**
- Look at which section you assigned the image to
- Check if that section appears in the final PDF

**Solution:**
- Try assigning to a different section
- Use "Reset Sections" to start fresh
- Reassign images to visible sections

---

## 🛠️ Debugging Steps

### **Step 1: Check Excluded Images**
```
1. Look in "Available Images" panel
2. Any image with "⛔ (EXCLUDED)" won't appear
3. Go to sidebar to un-exclude
```

### **Step 2: View Generated Tags**
```
1. Assign your images
2. Click "💾 Save & Update Content"
3. Click "🔍 Debug: View Generated Image Tags"
4. Verify tags are generated correctly
```

### **Step 3: Check Section Assignment**
```
1. Note which section has the image
2. Verify section name matches PDF sections
3. Try different sections if needed
```

### **Step 4: Reset and Try Again**
```
1. Click "🔄 Reset Sections"
2. Reassign images carefully
3. Click "💾 Save & Update Content"
4. Click "📄 Build PDF Now"
```

---

## ✅ Best Practices

### **DO:**
- ✅ Use the dropdown selectors (correct filenames)
- ✅ Check for excluded images first
- ✅ Use "Debug: View Generated Image Tags"
- ✅ Click "Save & Update Content" before building
- ✅ Assign images to major sections (not sub-sections)

### **DON'T:**
- ❌ Manually type filenames
- ❌ Assign excluded images
- ❌ Skip "Save & Update Content" step
- ❌ Assign multiple images to same section
- ❌ Build PDF without checking debug tags

---

## 🎯 Expected Behavior

### **Working Flow:**
```
1. Assign Image 1 to "SPECIAL FEATURES"
   → Shows "✅ Image 1" in section
   
2. Click "💾 Save & Update Content"
   → Success message appears
   
3. Open "🔍 Debug: View Generated Image Tags"
   → Shows: [IMAGE: predicted_image_1.png, caption: "Figure 1"]
   → Shows: "After section: SPECIAL FEATURES"
   
4. Click "📄 Build PDF Now"
   → PDF generates with image after SPECIAL FEATURES
```

### **Problem Flow:**
```
1. Assign Image 2 to "MECHANICAL SPECIFICATIONS"
   → Image 2 has "⛔ (EXCLUDED)" label
   
2. Click "💾 Save & Update Content"
   → Tag generated but marked with comment
   
3. Click "📄 Build PDF Now"
   → Image 2 doesn't appear (excluded)
   
SOLUTION: Un-exclude Image 2 in sidebar first!
```

---

## 📞 Quick Fixes

| Problem | Quick Fix |
|---------|-----------|
| Image not appearing | Check if it's excluded in sidebar |
| Wrong position | Reassign to correct section |
| Duplicate images | Click "Reset Sections" first |
| No images at all | Check "excluded_images" in sidebar |
| Some work, some don't | Check excluded status for each |

---

## 🔧 Developer Debug

If you need to debug further, check:

1. **Session State:**
   ```python
   st.write(st.session_state.excluded_images)
   ```

2. **Generated Markdown:**
   ```python
   st.text_area("Final Markdown", st.session_state.markdown_content)
   ```

3. **Image Positions:**
   ```python
   st.json(st.session_state.content_sections)
   ```

