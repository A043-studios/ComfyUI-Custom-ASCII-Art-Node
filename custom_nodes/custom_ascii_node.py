"""
Custom ASCII Art Node for ComfyUI
Based on FL_Ascii from ComfyUI_Fill-Nodes but simplified and optimized.

Features:
- Multiple predefined character sets
- Custom character support
- Color preservation options
- Adjustable spacing and font size
- Contrast enhancement
- Background color customization
- Batch processing support
"""

import torch
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os


class CustomAsciiNode:
    """
    Custom ASCII Art Node - Converts images to ASCII art with customizable parameters.
    Based on FL_Ascii but simplified and optimized for ComfyUI integration.
    """
    
    # Default character sets for different styles
    CHARACTER_SETS = {
        "classic": " .:-=+*#%@",
        "blocks": " ░▒▓█",
        "dots": " .·•●",
        "minimal": " .-+#",
        "extended": " .:-=+*#%@$&",
        "braille": " ⠁⠃⠇⠏⠟⠿⡿⣿",
        "custom": ""
    }
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "character_set": (list(cls.CHARACTER_SETS.keys()), {"default": "classic"}),
                "custom_characters": ("STRING", {"default": " .:-=+*#%@", "multiline": False}),
                "spacing": ("INT", {"default": 8, "min": 1, "max": 50, "step": 1}),
                "font_size": ("INT", {"default": 12, "min": 6, "max": 72, "step": 1}),
                "invert": ("BOOLEAN", {"default": False}),
                "preserve_color": ("BOOLEAN", {"default": True}),
                "background_color": ("STRING", {"default": "#000000"}),
                "contrast": ("FLOAT", {"default": 1.0, "min": 0.1, "max": 3.0, "step": 0.1}),
            }
        }
    
    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "convert_to_ascii"
    CATEGORY = "image/effects"

    DESCRIPTION = """
    Convert images to ASCII art with customizable parameters.

    Features:
    - Multiple character sets (classic, blocks, dots, braille, etc.)
    - Custom character strings
    - Color preservation or monochrome output
    - Adjustable spacing and font size
    - Contrast enhancement
    - Invertible brightness mapping
    - Custom background colors
    """
    
    def convert_to_ascii(self, image, character_set, custom_characters, spacing, 
                        font_size, invert, preserve_color, background_color, contrast):
        """Convert image to ASCII art"""
        
        # Get character set
        if character_set == "custom":
            chars = custom_characters if custom_characters else self.CHARACTER_SETS["classic"]
        else:
            chars = self.CHARACTER_SETS[character_set]
        
        if invert:
            chars = chars[::-1]  # Reverse character order
        
        # Parse background color
        bg_color = self._parse_color(background_color)
        
        # Process batch of images
        batch_size = image.shape[0]
        results = []
        
        for i in range(batch_size):
            # Convert tensor to PIL Image
            img_tensor = image[i]
            img_array = (img_tensor * 255).numpy().astype(np.uint8)
            pil_image = Image.fromarray(img_array, 'RGB')
            
            # Convert to ASCII
            ascii_image = self._image_to_ascii(
                pil_image, chars, spacing, font_size, 
                preserve_color, bg_color, contrast
            )
            
            # Convert back to tensor
            ascii_array = np.array(ascii_image).astype(np.float32) / 255.0
            ascii_tensor = torch.from_numpy(ascii_array)
            results.append(ascii_tensor)
        
        # Stack results back into batch
        result_batch = torch.stack(results, dim=0)
        return (result_batch,)
    
    def _parse_color(self, color_str):
        """Parse color string (hex format) to RGB tuple"""
        try:
            if color_str.startswith('#'):
                color_str = color_str[1:]
            if len(color_str) == 6:
                return tuple(int(color_str[i:i+2], 16) for i in (0, 2, 4))
            elif len(color_str) == 3:
                return tuple(int(color_str[i]*2, 16) for i in range(3))
        except:
            pass
        return (0, 0, 0)  # Default to black
    
    def _image_to_ascii(self, image, chars, spacing, font_size, preserve_color, bg_color, contrast):
        """Convert a single PIL image to ASCII art"""
        
        # Calculate new dimensions based on spacing
        new_width = image.width // spacing
        new_height = image.height // spacing
        
        # Resize image for ASCII conversion
        small_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Create output image
        output_image = Image.new('RGB', image.size, bg_color)
        draw = ImageDraw.Draw(output_image)
        
        # Try to load a monospace font, fallback to default
        font = self._get_font(font_size)
        
        # Convert each pixel to ASCII character
        for y in range(new_height):
            for x in range(new_width):
                # Get pixel color
                pixel = small_image.getpixel((x, y))
                r, g, b = pixel
                
                # Calculate brightness (0-255) with contrast adjustment
                brightness = int(0.299 * r + 0.587 * g + 0.114 * b)
                brightness = max(0, min(255, int(brightness * contrast)))
                
                # Map brightness to character
                char_index = int((brightness / 255.0) * (len(chars) - 1))
                char = chars[char_index]
                
                # Determine character color
                if preserve_color:
                    char_color = (r, g, b)
                else:
                    char_color = (255, 255, 255)  # White text
                
                # Draw character at position
                char_x = x * spacing
                char_y = y * spacing
                draw.text((char_x, char_y), char, font=font, fill=char_color)
        
        return output_image
    
    def _get_font(self, font_size):
        """Get the best available monospace font"""
        font_paths = [
            # Common monospace fonts on different systems
            "DejaVuSansMono.ttf",
            "Courier.ttf", 
            "consola.ttf",
            "Menlo.ttc",
            "Monaco.ttf",
            "/System/Library/Fonts/Courier.ttc",  # macOS
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",  # Linux
            "C:/Windows/Fonts/consola.ttf",  # Windows
        ]
        
        for font_path in font_paths:
            try:
                return ImageFont.truetype(font_path, font_size)
            except:
                continue
        
        # Fallback to default font
        try:
            return ImageFont.load_default()
        except:
            return ImageFont.load_default()


# Node registration
NODE_CLASS_MAPPINGS = {
    "CustomAsciiNode": CustomAsciiNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "CustomAsciiNode": "Custom ASCII Art"
}
