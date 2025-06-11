#!/usr/bin/env python3
"""
Installation script for ComfyUI Custom ASCII Node
"""

import os
import sys
import shutil
import argparse
from pathlib import Path


def find_comfyui_directory():
    """Try to find ComfyUI installation directory"""
    possible_paths = [
        Path.cwd() / "ComfyUI",
        Path.home() / "ComfyUI",
        Path("/opt/ComfyUI"),
        Path("/usr/local/ComfyUI"),
        Path("C:/ComfyUI") if sys.platform == "win32" else None,
    ]
    
    for path in possible_paths:
        if path and path.exists() and (path / "main.py").exists():
            return path
    
    return None


def install_node(comfyui_path, force=False):
    """Install the custom ASCII node to ComfyUI"""
    
    if not comfyui_path:
        print("❌ ComfyUI directory not found!")
        print("Please specify the path using --comfyui-path argument")
        return False
    
    comfyui_path = Path(comfyui_path)
    custom_nodes_dir = comfyui_path / "custom_nodes"
    
    if not custom_nodes_dir.exists():
        print(f"❌ Custom nodes directory not found: {custom_nodes_dir}")
        return False
    
    # Source files
    source_dir = Path(__file__).parent / "custom_nodes"
    target_dir = custom_nodes_dir / "custom_ascii_node"
    
    # Check if already installed
    if target_dir.exists() and not force:
        print(f"⚠️  Node already installed at: {target_dir}")
        print("Use --force to overwrite existing installation")
        return False
    
    try:
        # Remove existing installation if force is enabled
        if target_dir.exists() and force:
            shutil.rmtree(target_dir)
            print(f"🗑️  Removed existing installation")
        
        # Create target directory
        target_dir.mkdir(exist_ok=True)
        
        # Copy files
        for file_path in source_dir.glob("*.py"):
            target_file = target_dir / file_path.name
            shutil.copy2(file_path, target_file)
            print(f"📁 Copied: {file_path.name}")
        
        print(f"✅ Successfully installed Custom ASCII Node to: {target_dir}")
        print("\n📋 Next steps:")
        print("1. Restart ComfyUI")
        print("2. Look for 'Custom ASCII Art' under 'image/effects' category")
        print("3. Check the examples/ directory for workflow examples")
        
        return True
        
    except Exception as e:
        print(f"❌ Installation failed: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Install ComfyUI Custom ASCII Node")
    parser.add_argument(
        "--comfyui-path",
        type=str,
        help="Path to ComfyUI installation directory"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force overwrite existing installation"
    )
    parser.add_argument(
        "--auto-detect",
        action="store_true",
        help="Automatically detect ComfyUI installation"
    )
    
    args = parser.parse_args()
    
    print("🎨 ComfyUI Custom ASCII Node Installer")
    print("=" * 40)
    
    # Determine ComfyUI path
    comfyui_path = None
    
    if args.comfyui_path:
        comfyui_path = Path(args.comfyui_path)
    elif args.auto_detect:
        comfyui_path = find_comfyui_directory()
        if comfyui_path:
            print(f"🔍 Auto-detected ComfyUI at: {comfyui_path}")
    else:
        # Interactive mode
        comfyui_path = find_comfyui_directory()
        if comfyui_path:
            response = input(f"Found ComfyUI at: {comfyui_path}\nUse this path? (y/n): ")
            if response.lower() != 'y':
                comfyui_path = None
        
        if not comfyui_path:
            path_input = input("Enter ComfyUI installation path: ")
            comfyui_path = Path(path_input) if path_input else None
    
    # Install the node
    if install_node(comfyui_path, args.force):
        print("\n🎉 Installation completed successfully!")
    else:
        print("\n💥 Installation failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
