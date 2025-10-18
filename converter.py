"""
SMU Presentation Converter - Core Logic
"""
import os
import re
import tempfile
from pptx import Presentation
from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE_TYPE


def extract_slide_content(slide):
    """Extract title and body text from a slide"""
    title = ""
    body = []
    
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
            
        text = shape.text.strip()
        if not text:
            continue
        
        # Check if it's a title
        try:
            if shape.is_placeholder and shape.placeholder_format.type == 1:
                title = text
                continue
        except:
            pass
        
        # If no title yet and text is short and at top, it's likely a title
        if not title and len(text) < 100 and '\n' not in text:
            if hasattr(shape, 'top') and shape.top.inches < 2.0:
                title = text
                continue
        
        # Otherwise it's body text
        body.append(text)
    
    return title, body


def get_slide_images(slide):
    """Extract images from a slide"""
    images = []
    for shape in slide.shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            images.append(shape.image)
    return images


def remove_body_placeholders(slide):
    """Remove body placeholders but keep title"""
    to_remove = []
    for shape in slide.shapes:
        try:
            if shape.is_placeholder:
                ptype = shape.placeholder_format.type
                # Keep title placeholders (1 and 3), remove others
                if ptype not in [1, 3]:
                    to_remove.append(shape)
        except:
            pass
    
    for shape in to_remove:
        sp = shape.element
        sp.getparent().remove(sp)


def convert(template_path, source_path, output_path):
    """Convert presentation to SMU template"""
    print(f"Converting: {source_path}")
    
    # Load files
    source = Presentation(source_path)
    output = Presentation(template_path)
    
    # Clear template slides
    while len(output.slides) > 0:
        rId = output.slides._sldIdLst[0].rId
        output.part.drop_rel(rId)
        del output.slides._sldIdLst[0]
    
    # Get layouts
    title_layout = output.slide_layouts[3]
    content_layout = output.slide_layouts[22]
    
    # Process slides
    for idx, src_slide in enumerate(source.slides):
        title, body = extract_slide_content(src_slide)
        images = get_slide_images(src_slide)
        
        if idx == 0:
            # Title slide
            new_slide = output.slides.add_slide(title_layout)
            
            # Set title
            for shape in new_slide.shapes:
                try:
                    if shape.is_placeholder and shape.placeholder_format.type == 3:
                        if title:
                            # Clean title
                            title = re.sub(r'Module\s+\d+\s*[-–]\s*', '', title, flags=re.IGNORECASE)
                            title = re.sub(r'(Professor|Dr\.)\s+\w+', '', title, flags=re.IGNORECASE)
                            shape.text = title.strip()
                        break
                except:
                    pass
            
            remove_body_placeholders(new_slide)
        else:
            # Content slide
            new_slide = output.slides.add_slide(content_layout)
            
            # Set title
            for shape in new_slide.shapes:
                try:
                    if shape.is_placeholder and shape.placeholder_format.type == 1:
                        if title:
                            shape.text = title
                        break
                except:
                    pass
            
            # Add images or text
            if images:
                for img in images:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{img.ext}") as tmp:
                        tmp.write(img.blob)
                        tmp_path = tmp.name
                    
                    try:
                        # Calculate max dimensions that fit on slide
                        max_width = Inches(11.0)
                        max_height = Inches(5.5)  # Leave room for title (1.5" top) and margin (0.5" bottom)
                        left = Inches(1.17)
                        top = Inches(1.5)
                        
                        # Add picture and let it maintain aspect ratio
                        pic = new_slide.shapes.add_picture(tmp_path, left, top, width=max_width)
                        
                        # If height exceeds max, scale down by height instead
                        if pic.height > max_height:
                            # Remove the picture and re-add with height constraint
                            sp = pic.element
                            sp.getparent().remove(sp)
                            pic = new_slide.shapes.add_picture(tmp_path, left, top, height=max_height)
                            # Re-center horizontally after height-based scaling
                            pic.left = Inches((13.33 - (pic.width / 914400)) / 2)
                    finally:
                        os.unlink(tmp_path)
                
                remove_body_placeholders(new_slide)
            
            elif body:
                for shape in new_slide.shapes:
                    try:
                        if shape.is_placeholder and shape.placeholder_format.type == 7:
                            tf = shape.text_frame
                            tf.clear()
                            
                            for text in body:
                                for line in text.split('\n'):
                                    line = line.strip()
                                    if line:
                                        p = tf.add_paragraph()
                                        p.text = line
                                        p.level = 0
                            break
                    except:
                        pass
    
    output.save(output_path)
    print(f"Saved: {output_path}")
    return output_path