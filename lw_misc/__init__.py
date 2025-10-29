"""
LW_misc - Lamewarden Miscellaneous Tools and Utilities

A collection of useful miscellaneous tools and utilities for image processing, 
file manipulation, and data conversion.
"""

__version__ = "0.1.0"
__author__ = "Lamewarden Team"
__email__ = "lamewarden@example.com"

# Import main modules for easy access
try:
    from . import defish
    from . import extract_images_from_svg
    from . import masks_convertor
    from . import files_manipulators
    from . import predict
    from . import unet_tools
except ImportError as e:
    # Handle cases where optional dependencies might not be installed
    import warnings
    warnings.warn(f"Some modules could not be imported: {e}")

__all__ = [
    "defish",
    "extract_images_from_svg",
    "masks_convertor",
    "files_manipulators",
    "predict",
    "unet_tools",
]