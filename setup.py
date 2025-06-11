#!/usr/bin/env python3
"""
Setup script for Custom ASCII Node
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="comfyui-custom-ascii-node",
    version="1.0.0",
    author="Custom Node Developer",
    description="A custom ASCII art node for ComfyUI with enhanced features",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/comfyui-custom-ascii-node",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "torch",
        "numpy",
        "Pillow",
    ],
    keywords="comfyui, ascii art, image processing, custom node",
)
