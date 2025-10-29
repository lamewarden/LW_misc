# LW_misc - Lamewarden Miscellaneous Tools and Utilities

A collection of useful miscellaneous tools and utilities for image processing, file manipulation, and data conversion.

## Features

### Image Processing Tools
- **defish**: Remove fisheye distortion from images
- **extract_images_from_svg**: Extract embedded images from SVG files
- **masks_convertor**: Convert between different mask formats and extract masks from XML annotations

### Segmentation Tools
- **predict**: Advanced segmentation prediction using U-Net, SAM, and YOLO models
- **unet_tools**: U-Net model architecture and utilities for image segmentation

### File Manipulation Tools
- **files_manipulators**: Various file handling and manipulation utilities

## Installation

### From GitHub
```bash
pip install git+https://github.com/lamewarden/LW_misc.git
```

### For development
```bash
git clone https://github.com/lamewarden/LW_misc.git
cd LW_misc  
pip install -e .[dev]
```

### Windows Installation Note
If you encounter NumPy compilation errors on Windows, install NumPy first via conda:
```bash
conda install numpy
# or
micromamba install numpy -c conda-forge
```
Then install this package.

## Quick Start

### Defish Images
```python
from lw_misc import defish

# Remove fisheye distortion
corrected_image = defish.correct_fisheye_distortion(fisheye_image, camera_matrix, dist_coeffs)
```

### Extract Images from SVG
```python
from lw_misc import extract_images_from_svg

# Extract embedded images
images = extract_images_from_svg.extract_images("path/to/file.svg")
```

### Convert Masks
```python
from lw_misc import masks_convertor

# Convert XML annotations to masks
converter = masks_convertor.MaskConverter()
masks = converter.xml_to_mask("annotations.xml")
```

### Segmentation
```python
from lw_misc import predict

# U-Net segmentation
unet_predictor = predict.UnetPredictor("model.pth", image, bboxes)
masks = unet_predictor.predict()

# SAM segmentation
sam_masks = predict.SAM_predict("sam_model.pth", image, bboxes)

# YOLO segmentation
yolo_masks = predict.Yolo_predict("yolo_model.pt", image, bboxes)
```

### File Manipulation
```python
from lw_misc import files_manipulators

# Perform file operations
files_manipulators.batch_rename_files("path/to/directory", pattern="*.jpg")
```

## Command Line Tools

The package includes several command-line utilities:

- `lw-defish`: Remove fisheye distortion from images
- `lw-extract-svg-images`: Extract images from SVG files
- `lw-convert-masks`: Convert mask formats and extract from XML
- `lw-manipulate-files`: File manipulation utilities
- `lw-unet-predict`: U-Net based image segmentation prediction

## Requirements

- Python >= 3.8
- NumPy >= 1.20.0
- OpenCV >= 4.5.0
- SciPy >= 1.7.0
- PyTorch >= 1.9.0
- torchvision >= 0.10.0
- matplotlib >= 3.4.0
- Pillow >= 8.0.0
- lxml >= 4.6.0
- scikit-image >= 0.18.0
- ultralytics >= 8.0.0
- segment-anything >= 1.0

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Please read CONTRIBUTING.md for details on our code of conduct and the process for submitting pull requests.

## Authors

- **Lamewarden Team** - *Initial work*

## Acknowledgments

- Built for versatile image processing and file manipulation tasks
- Designed for scientific research and data processing workflows