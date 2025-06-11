#!/usr/bin/env python3
"""
Test script for the Custom ASCII Node
"""

import torch
import numpy as np
from PIL import Image
import sys
import os

# Add the custom_nodes directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'custom_nodes'))

from custom_ascii_node import CustomAsciiNode


def create_test_image():
    """Create a simple test image"""
    # Create a gradient image
    width, height = 200, 150
    image = Image.new('RGB', (width, height))
    pixels = []
    
    for y in range(height):
        for x in range(width):
            # Create a gradient from black to white
            intensity = int((x / width) * 255)
            pixels.append((intensity, intensity, intensity))
    
    image.putdata(pixels)
    return image


def test_ascii_node():
    """Test the ASCII node with different parameters"""
    
    # Create test image
    test_img = create_test_image()
    
    # Convert PIL image to tensor (ComfyUI format)
    img_array = np.array(test_img).astype(np.float32) / 255.0
    img_tensor = torch.from_numpy(img_array).unsqueeze(0)  # Add batch dimension
    
    # Initialize the node
    ascii_node = CustomAsciiNode()
    
    # Test different character sets
    test_cases = [
        {
            "name": "Classic ASCII",
            "params": {
                "character_set": "classic",
                "custom_characters": "",
                "spacing": 8,
                "font_size": 12,
                "invert": False,
                "preserve_color": False,
                "background_color": "#000000",
                "contrast": 1.0
            }
        },
        {
            "name": "Block Characters",
            "params": {
                "character_set": "blocks",
                "custom_characters": "",
                "spacing": 6,
                "font_size": 14,
                "invert": False,
                "preserve_color": True,
                "background_color": "#000000",
                "contrast": 1.5
            }
        },
        {
            "name": "Custom Characters",
            "params": {
                "character_set": "custom",
                "custom_characters": "01",
                "spacing": 10,
                "font_size": 16,
                "invert": True,
                "preserve_color": False,
                "background_color": "#ffffff",
                "contrast": 2.0
            }
        }
    ]
    
    print("Testing Custom ASCII Node...")
    print("=" * 50)
    
    for i, test_case in enumerate(test_cases):
        print(f"\nTest {i+1}: {test_case['name']}")
        print("-" * 30)
        
        try:
            # Run the node
            result = ascii_node.convert_to_ascii(
                img_tensor,
                **test_case['params']
            )
            
            # Extract result tensor
            result_tensor = result[0]
            print(f"✓ Success! Output shape: {result_tensor.shape}")
            
            # Convert back to PIL and save
            result_array = (result_tensor[0] * 255).numpy().astype(np.uint8)
            result_image = Image.fromarray(result_array, 'RGB')
            
            # Save result
            output_filename = f"ascii_test_{i+1}_{test_case['name'].lower().replace(' ', '_')}.png"
            result_image.save(output_filename)
            print(f"✓ Saved result to: {output_filename}")
            
        except Exception as e:
            print(f"✗ Error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("Testing complete!")


if __name__ == "__main__":
    test_ascii_node()
