#!/usr/bin/env python3
"""
Demonstration script comparing Custom ASCII Node features
"""

import torch
import numpy as np
from PIL import Image, ImageDraw
import sys
import os

# Add the custom_nodes directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'custom_nodes'))

from custom_ascii_node import CustomAsciiNode


def create_demo_image():
    """Create a more interesting demo image with gradients and shapes"""
    width, height = 300, 200
    image = Image.new('RGB', (width, height), (0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # Create a gradient background
    for y in range(height):
        for x in range(width):
            # Create a radial gradient
            center_x, center_y = width // 2, height // 2
            distance = ((x - center_x) ** 2 + (y - center_y) ** 2) ** 0.5
            max_distance = ((center_x) ** 2 + (center_y) ** 2) ** 0.5
            intensity = int(255 * (1 - distance / max_distance))
            intensity = max(0, min(255, intensity))
            
            # Add some color variation
            r = intensity
            g = intensity // 2
            b = intensity // 3
            
            image.putpixel((x, y), (r, g, b))
    
    # Add some geometric shapes
    draw.ellipse([50, 50, 150, 100], fill=(255, 255, 255))
    draw.rectangle([200, 120, 280, 180], fill=(128, 128, 128))
    draw.polygon([(20, 150), (80, 120), (80, 180)], fill=(200, 100, 50))
    
    return image


def demonstrate_features():
    """Demonstrate different features of the Custom ASCII Node"""
    
    # Create demo image
    demo_img = create_demo_image()
    demo_img.save("demo_input.png")
    print("Created demo input image: demo_input.png")
    
    # Convert PIL image to tensor (ComfyUI format)
    img_array = np.array(demo_img).astype(np.float32) / 255.0
    img_tensor = torch.from_numpy(img_array).unsqueeze(0)  # Add batch dimension
    
    # Initialize the node
    ascii_node = CustomAsciiNode()
    
    # Demonstration cases
    demos = [
        {
            "name": "Classic ASCII Art",
            "description": "Traditional ASCII with classic characters",
            "params": {
                "character_set": "classic",
                "custom_characters": "",
                "spacing": 6,
                "font_size": 10,
                "invert": False,
                "preserve_color": False,
                "background_color": "#000000",
                "contrast": 1.0
            }
        },
        {
            "name": "Colored Block Art",
            "description": "Unicode blocks with preserved colors",
            "params": {
                "character_set": "blocks",
                "custom_characters": "",
                "spacing": 8,
                "font_size": 12,
                "invert": False,
                "preserve_color": True,
                "background_color": "#000000",
                "contrast": 1.2
            }
        },
        {
            "name": "High Contrast Dots",
            "description": "Dot characters with enhanced contrast",
            "params": {
                "character_set": "dots",
                "custom_characters": "",
                "spacing": 5,
                "font_size": 14,
                "invert": False,
                "preserve_color": True,
                "background_color": "#001122",
                "contrast": 2.0
            }
        },
        {
            "name": "Braille Pattern",
            "description": "Braille characters for unique texture",
            "params": {
                "character_set": "braille",
                "custom_characters": "",
                "spacing": 4,
                "font_size": 8,
                "invert": False,
                "preserve_color": True,
                "background_color": "#000000",
                "contrast": 1.5
            }
        },
        {
            "name": "Binary Matrix Style",
            "description": "Matrix-style binary with inverted mapping",
            "params": {
                "character_set": "custom",
                "custom_characters": "01",
                "spacing": 8,
                "font_size": 12,
                "invert": True,
                "preserve_color": False,
                "background_color": "#000000",
                "contrast": 1.8
            }
        },
        {
            "name": "Minimal White on Black",
            "description": "Clean minimal style with white background",
            "params": {
                "character_set": "minimal",
                "custom_characters": "",
                "spacing": 10,
                "font_size": 16,
                "invert": True,
                "preserve_color": False,
                "background_color": "#ffffff",
                "contrast": 1.0
            }
        }
    ]
    
    print("\n" + "=" * 70)
    print("CUSTOM ASCII NODE FEATURE DEMONSTRATION")
    print("=" * 70)
    
    for i, demo in enumerate(demos, 1):
        print(f"\n{i}. {demo['name']}")
        print(f"   {demo['description']}")
        print("-" * 50)
        
        try:
            # Run the node
            result = ascii_node.convert_to_ascii(
                img_tensor,
                **demo['params']
            )
            
            # Extract result tensor
            result_tensor = result[0]
            print(f"✓ Success! Output shape: {result_tensor.shape}")
            
            # Convert back to PIL and save
            result_array = (result_tensor[0] * 255).numpy().astype(np.uint8)
            result_image = Image.fromarray(result_array, 'RGB')
            
            # Save result
            filename = f"demo_{i:02d}_{demo['name'].lower().replace(' ', '_')}.png"
            result_image.save(filename)
            print(f"✓ Saved: {filename}")
            
            # Print parameter summary
            params = demo['params']
            print(f"   Character Set: {params['character_set']}")
            print(f"   Spacing: {params['spacing']}, Font Size: {params['font_size']}")
            print(f"   Colors: {'Preserved' if params['preserve_color'] else 'Monochrome'}")
            print(f"   Contrast: {params['contrast']}x")
            
        except Exception as e:
            print(f"✗ Error: {str(e)}")
    
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE!")
    print("=" * 70)
    print("\nFiles created:")
    print("- demo_input.png (original image)")
    for i, demo in enumerate(demos, 1):
        filename = f"demo_{i:02d}_{demo['name'].lower().replace(' ', '_')}.png"
        print(f"- {filename}")
    
    print(f"\nTotal variations: {len(demos)}")
    print("Each demonstrates different aspects of the Custom ASCII Node.")


if __name__ == "__main__":
    demonstrate_features()
