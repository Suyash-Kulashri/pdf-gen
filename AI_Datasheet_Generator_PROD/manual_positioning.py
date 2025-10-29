"""
Manual Image Positioning - Pure Streamlit Interface
No JavaScript, no drag-drop, just simple dropdowns and buttons
"""

import streamlit as st
from typing import List, Dict, Optional
import re


class ManualImagePositioning:
    """Pure Streamlit image positioning interface"""
    
    def __init__(self):
        self.initialize_session_state()
    
    def initialize_session_state(self):
        """Initialize session state variables"""
        if 'content_sections' not in st.session_state:
            st.session_state.content_sections = []
        if 'trigger_pdf_build' not in st.session_state:
            st.session_state.trigger_pdf_build = False
    
    def parse_content_into_sections(self, markdown_content: str) -> List[Dict]:
        """
        Parse markdown content into sections split by ## headers
        Removes all existing image tags to start fresh
        
        Args:
            markdown_content: The markdown content to parse
            
        Returns:
            List of section dictionaries with id, title, content, has_image, image_index
        """
        sections = []
        
        # First, remove ALL existing image tags from the content
        cleaned_content = re.sub(r'\[IMAGE:.*?\]', '', markdown_content, flags=re.DOTALL)
        cleaned_content = re.sub(r'\[IMAGE_PLACEHOLDER:.*?\]', '', cleaned_content, flags=re.DOTALL)
        
        # Clean up extra blank lines
        cleaned_content = re.sub(r'\n\n\n+', '\n\n', cleaned_content)
        
        # Split by ## headers
        parts = re.split(r'^## (.+)$', cleaned_content, flags=re.MULTILINE)
        
        # Handle content before first header (title section)
        if parts[0].strip():
            sections.append({
                'id': 0,
                'title': 'Title & Introduction',
                'content': parts[0].strip(),
                'has_image': False,
                'image_index': None,
                'image_indices': []  # Support multiple images
            })
        
        # Process header sections
        for i in range(1, len(parts), 2):
            if i + 1 < len(parts):
                title = parts[i].strip()
                content = parts[i + 1].strip()
                
                sections.append({
                    'id': len(sections),
                    'title': title,
                    'content': content,
                    'has_image': False,
                    'image_index': None,
                    'image_indices': []  # Support multiple images
                })
        
        return sections
    
    def render_interface(self):
        """Main UI - render the complete interface"""
        
        # Check if we have required data
        if 'markdown_content' not in st.session_state:
            st.warning("⚠️ Please generate content first using the 'Generate AI Content' button.")
            return
        
        if 'extracted_images' not in st.session_state or not st.session_state.extracted_images:
            st.warning("⚠️ No images extracted from the PDF. Cannot position images.")
            return
        
        # Parse content into sections if not already done OR if reset is requested
        if not st.session_state.content_sections or st.session_state.get('reset_sections', False):
            st.session_state.content_sections = self.parse_content_into_sections(
                st.session_state.markdown_content
            )
            st.session_state.reset_sections = False
        
        st.header("🎯 Manual Image Positioning")
        st.markdown("**Assign images to sections using the dropdowns below**")
        
        # Two-column layout
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📝 Content Sections")
            st.markdown("Select which image appears after each section")
            
            # Render each section
            for section in st.session_state.content_sections:
                self.render_section_card(section)
        
        with col2:
            st.subheader("🖼️ Available Images")
            st.markdown(f"**{len(st.session_state.extracted_images)} images extracted**")
            
            # Show image previews
            excluded_images = st.session_state.get('excluded_images', set())
            
            for i, img_data in enumerate(st.session_state.extracted_images):
                filename = img_data['filename']
                is_excluded = filename in excluded_images
                
                expander_label = f"Image {i + 1}: {filename}"
                if is_excluded:
                    expander_label += " ⛔ (EXCLUDED)"
                
                with st.expander(expander_label, expanded=False):
                    try:
                        from PIL import Image
                        import io
                        pil_image = Image.open(io.BytesIO(img_data['data']))
                        st.image(pil_image, use_column_width=True)
                        
                        if is_excluded:
                            st.warning("⚠️ This image is excluded and will NOT appear in the PDF")
                            st.info("💡 Go to sidebar settings to un-exclude this image")
                        else:
                            # Show usage count
                            usage_count = sum(1 for s in st.session_state.content_sections 
                                            if s.get('has_image') and s.get('image_index') == i)
                            if usage_count > 0:
                                st.success(f"✅ Used in {usage_count} section(s)")
                            else:
                                st.info("📷 Available")
                    except Exception as e:
                        st.error(f"Error displaying image: {e}")
        
        # Action buttons at bottom
        st.divider()
        self.render_action_buttons()
    
    def render_section_card(self, section: Dict):
        """Render a single section card with controls"""
        
        with st.container():
            # Section header
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.markdown(f"### {section['title']}")
            
            with col2:
                # Show count of assigned images
                image_indices = section.get('image_indices', [])
                if image_indices:
                    st.success(f"✅ {len(image_indices)} image(s)")
            
            # Content preview
            content_preview = section['content'][:200] + "..." if len(section['content']) > 200 else section['content']
            st.text(content_preview)
            
            # Image selection mode toggle
            use_multiple = st.checkbox(
                "Select multiple images",
                value=len(section.get('image_indices', [])) > 1,
                key=f"multi_{section['id']}"
            )
            
            if use_multiple:
                # Multi-select mode
                st.markdown("**Select multiple images:**")
                
                # Create image options for multiselect
                image_options = {
                    i: f"Image {i + 1}: {img['filename']}" 
                    for i, img in enumerate(st.session_state.extracted_images)
                }
                
                # Get current selections
                current_selections = section.get('image_indices', [])
                
                selected_images = st.multiselect(
                    "Choose images (in order they'll appear):",
                    options=list(image_options.keys()),
                    format_func=lambda x: image_options[x],
                    default=current_selections,
                    key=f"multiselect_{section['id']}"
                )
                
                col_apply, col_clear = st.columns(2)
                
                with col_apply:
                    if st.button("Apply", key=f"apply_multi_{section['id']}", use_container_width=True):
                        section['image_indices'] = selected_images
                        section['has_image'] = len(selected_images) > 0
                        # Keep single image_index for backward compatibility
                        section['image_index'] = selected_images[0] if selected_images else None
                        st.success(f"{len(selected_images)} image(s) assigned")
                        st.rerun()
                
                with col_clear:
                    if st.button("Clear All", key=f"clear_multi_{section['id']}", use_container_width=True):
                        section['image_indices'] = []
                        section['has_image'] = False
                        section['image_index'] = None
                        st.success("Images removed")
                        st.rerun()
                
                # Show preview of selected images
                if selected_images:
                    st.markdown("**Selected images (in order):**")
                    cols = st.columns(min(len(selected_images), 3))
                    for idx, img_idx in enumerate(selected_images):
                        with cols[idx % 3]:
                            if img_idx < len(st.session_state.extracted_images):
                                img_data = st.session_state.extracted_images[img_idx]
                                try:
                                    from PIL import Image
                                    import io
                                    pil_image = Image.open(io.BytesIO(img_data['data']))
                                    st.image(pil_image, caption=f"#{idx+1}: Image {img_idx + 1}", use_column_width=True)
                                except:
                                    pass
            else:
                # Single-select mode (original)
                col_a, col_b, col_c = st.columns([3, 1, 1])
                
                with col_a:
                    # Create image options
                    image_options = ["No image"] + [
                        f"Image {i + 1}: {img['filename']}" 
                        for i, img in enumerate(st.session_state.extracted_images)
                    ]
                    
                    # Get current selection (use first from image_indices if available)
                    image_indices = section.get('image_indices', [])
                    current_selection = 0  # "No image"
                    if image_indices:
                        current_selection = image_indices[0] + 1
                    elif section.get('has_image') and section.get('image_index') is not None:
                        current_selection = section['image_index'] + 1
                    
                    selected = st.selectbox(
                        "Select image:",
                        options=range(len(image_options)),
                        format_func=lambda x: image_options[x],
                        index=current_selection,
                        key=f"select_{section['id']}"
                    )
                
                with col_b:
                    if st.button("Apply", key=f"apply_{section['id']}"):
                        if selected == 0:
                            # Remove image
                            section['has_image'] = False
                            section['image_index'] = None
                            section['image_indices'] = []
                            st.success("Image removed")
                        else:
                            # Assign single image
                            section['has_image'] = True
                            section['image_index'] = selected - 1
                            section['image_indices'] = [selected - 1]
                            st.success(f"Image {selected} assigned")
                        st.rerun()
                
                with col_c:
                    if section.get('has_image'):
                        if st.button("Remove", key=f"remove_{section['id']}"):
                            section['has_image'] = False
                            section['image_index'] = None
                            section['image_indices'] = []
                            st.success("Image removed")
                            st.rerun()
            
            st.divider()
    
    def render_action_buttons(self):
        """Render action buttons at bottom"""
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("🔄 Clear All", use_container_width=True):
                for section in st.session_state.content_sections:
                    section['has_image'] = False
                    section['image_index'] = None
                    section['image_indices'] = []
                st.success("All image assignments cleared")
                st.rerun()
        
        with col2:
            if st.button("💾 Save & Update Content", use_container_width=True, type="primary"):
                # Rebuild markdown with image tags
                new_markdown = self.rebuild_markdown_with_images()
                st.session_state.markdown_content = new_markdown
                st.success("✅ Content updated with image positions!")
                st.rerun()
        
        with col3:
            if st.button("📄 Build PDF Now", use_container_width=True):
                # Rebuild markdown first
                new_markdown = self.rebuild_markdown_with_images()
                st.session_state.markdown_content = new_markdown
                # Set trigger for PDF build
                st.session_state.trigger_pdf_build = True
                st.success("✅ Generating PDF with positioned images...")
                st.rerun()
        
        with col4:
            if st.button("🔄 Reset Sections", use_container_width=True):
                # Reset sections to re-parse content
                st.session_state.reset_sections = True
                st.session_state.content_sections = []
                st.success("Sections reset! All AI image placements removed.")
                st.rerun()
        
        # Show summary
        positioned_count = sum(1 for s in st.session_state.content_sections if s.get('has_image'))
        total_sections = len(st.session_state.content_sections)
        st.info(f"📊 {positioned_count} of {total_sections} sections have images assigned")
        
        # Debug: Show what will be in the markdown
        if positioned_count > 0:
            with st.expander("🔍 Debug: View Generated Image Tags"):
                st.markdown("**Image tags that will be inserted:**")
                for section in st.session_state.content_sections:
                    # Get all image indices for this section
                    image_indices = section.get('image_indices', [])
                    if not image_indices and section.get('has_image') and section.get('image_index') is not None:
                        image_indices = [section['image_index']]
                    
                    if image_indices:
                        st.markdown(f"**After section: {section['title']}**")
                        for img_idx in image_indices:
                            if img_idx < len(st.session_state.extracted_images):
                                img_data = st.session_state.extracted_images[img_idx]
                                filename = img_data['filename']
                                caption = st.session_state.get('edited_captions', {}).get(filename, f"Figure {img_idx + 1}")
                                tag = f"[IMAGE: {filename}, caption: \"{caption}\"]"
                                st.code(tag)
                        st.divider()
    
    def rebuild_markdown_with_images(self) -> str:
        """
        Rebuild markdown content with [IMAGE: ...] tags at correct positions
        Removes ALL existing image tags first, then adds only manually positioned ones
        
        Returns:
            Updated markdown string with image tags
        """
        new_content_parts = []
        
        for section in st.session_state.content_sections:
            # Get section content and remove ALL existing image tags
            content = section['content']
            
            # Remove all [IMAGE: ...] and [IMAGE_PLACEHOLDER: ...] tags
            content = re.sub(r'\[IMAGE:.*?\]', '', content, flags=re.DOTALL)
            content = re.sub(r'\[IMAGE_PLACEHOLDER:.*?\]', '', content, flags=re.DOTALL)
            
            # Clean up extra blank lines
            content = re.sub(r'\n\n\n+', '\n\n', content)
            content = content.strip()
            
            # Add section content
            if section['id'] == 0:
                # Title section (no ## header)
                new_content_parts.append(content)
            else:
                # Regular section with ## header
                new_content_parts.append(f"## {section['title']}")
                new_content_parts.append("")
                new_content_parts.append(content)
            
            # Add image tags if assigned (support multiple images)
            image_indices = section.get('image_indices', [])
            if not image_indices and section.get('has_image') and section.get('image_index') is not None:
                # Backward compatibility: single image_index
                image_indices = [section['image_index']]
            
            if image_indices:
                excluded_images = st.session_state.get('excluded_images', set())
                
                for img_idx in image_indices:
                    if img_idx < len(st.session_state.extracted_images):
                        img_data = st.session_state.extracted_images[img_idx]
                        filename = img_data['filename']
                        
                        # Check if image is excluded
                        if filename in excluded_images:
                            # Skip excluded images
                            new_content_parts.append("")
                            new_content_parts.append(f"<!-- Image {filename} excluded by user -->")
                            continue
                        
                        # Get custom caption if exists
                        caption = st.session_state.get('edited_captions', {}).get(filename, f"Figure {img_idx + 1}")
                        
                        new_content_parts.append("")
                        new_content_parts.append(f"[IMAGE: {filename}, caption: \"{caption}\"]")
            
            new_content_parts.append("")
        
        return "\n".join(new_content_parts)


def render_manual_positioning_interface():
    """Convenience function to render the interface"""
    positioner = ManualImagePositioning()
    positioner.render_interface()

