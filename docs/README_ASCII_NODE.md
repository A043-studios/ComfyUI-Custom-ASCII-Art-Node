# Custom ASCII Art Node for ComfyUI

A custom node for ComfyUI that converts images to ASCII art, based on the FL_Ascii node from ComfyUI_Fill-Nodes but simplified and optimized.

## Features

- **Multiple Character Sets**: Choose from predefined character sets or use custom characters
- **Color Preservation**: Option to maintain original image colors in ASCII output
- **Adjustable Spacing**: Control the density of ASCII characters
- **Font Size Control**: Adjust the size of ASCII characters
- **Contrast Enhancement**: Boost contrast for better ASCII representation
- **Invert Option**: Reverse character brightness mapping
- **Background Color**: Customizable background color
- **Batch Processing**: Process multiple images simultaneously

## Character Sets

The node includes several predefined character sets:

- **Classic**: ` .:-=+*#%@` - Traditional ASCII art characters
- **Blocks**: ` ░▒▓█` - Unicode block characters for solid appearance
- **Dots**: ` .·•●` - Dot-based characters for subtle effects
- **Minimal**: ` .-+#` - Simple character set for clean look
- **Extended**: ` .:-=+*#%@$&` - Extended character set for more detail
- **Braille**: ` ⠁⠃⠇⠏⠟⠿⡿⣿` - Braille characters for unique texture
- **Custom**: Use your own character string

## Parameters

### Required Inputs

- **image**: Input image tensor (IMAGE type)
- **character_set**: Choose from predefined sets or "custom"
- **custom_characters**: String of characters to use when "custom" is selected
- **spacing**: Distance between characters (1-50, default: 8)
- **font_size**: Size of ASCII characters (6-72, default: 12)
- **invert**: Reverse brightness-to-character mapping (Boolean)
- **preserve_color**: Keep original image colors (Boolean, default: True)
- **background_color**: Background color in hex format (default: "#000000")
- **contrast**: Contrast multiplier (0.1-3.0, default: 1.0)

## Installation

1. Copy the `custom_ascii_node.py` file to your ComfyUI `custom_nodes` directory
2. Restart ComfyUI
3. The node will appear under "image/effects" category as "Custom ASCII Art"

## Usage Examples

### Basic ASCII Art
```python
# Simple black and white ASCII
character_set = "classic"
preserve_color = False
spacing = 8
font_size = 12
```

### Colored Block Art
```python
# Colored block characters
character_set = "blocks"
preserve_color = True
spacing = 6
font_size = 14
contrast = 1.5
```

### Custom Binary Art
```python
# Binary-style ASCII
character_set = "custom"
custom_characters = "01"
invert = True
background_color = "#ffffff"
```

## Technical Details

### Font Handling
The node automatically searches for monospace fonts in this order:
1. DejaVuSansMono.ttf
2. Courier.ttf
3. consola.ttf
4. System-specific paths (macOS, Linux, Windows)
5. Default PIL font (fallback)

### Color Processing
- Brightness calculation uses standard luminance formula: `0.299*R + 0.587*G + 0.114*B`
- Character mapping is linear based on brightness values
- Color preservation maintains original RGB values for each character

### Performance
- Processes images in batches efficiently
- Uses PIL for image operations and font rendering
- Memory-efficient tensor operations

## Comparison with FL_Ascii

### Improvements
- Simplified parameter interface
- Better font fallback system
- Added contrast control
- More character set options
- Cleaner code structure
- Better error handling

### Differences
- Removed complex font scanning (simplified)
- No sequence mode (brightness-based only)
- Streamlined for ComfyUI integration
- Added braille character support

## Testing

Run the included test script to verify functionality:

```bash
python test_ascii_node.py
```

This will create sample ASCII art images with different parameter combinations.

## License

Based on FL_Ascii from ComfyUI_Fill-Nodes. Modified and simplified for educational purposes.

## Contributing

Feel free to submit improvements, bug fixes, or additional character sets!
