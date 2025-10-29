from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="lw-misc",
    version="0.1.0",
    author="Lamewarden",
    author_email="lamewarden@example.com",
    description="Lamewarden Miscellaneous Tools and Utilities",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/lamewarden/LW_misc",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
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
        "numpy>=1.21.0,<2.3.0",
        "opencv-python>=4.5.0",
        "scipy>=1.7.0",
        "torch>=1.9.0",
        "torchvision>=0.10.0",
        "matplotlib>=3.4.0",
        "Pillow>=8.0.0",
        "lxml>=4.6.0",
        "scikit-image>=0.18.0",
        "ultralytics>=8.0.0",
        "segment-anything>=1.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black>=21.0",
            "flake8>=3.9",
            "mypy>=0.910",
        ],
    },
    entry_points={
        "console_scripts": [
            "lw-defish=lw_misc.defish:main",
            "lw-extract-svg-images=lw_misc.extract_images_from_svg:main",
            "lw-convert-masks=lw_misc.masks_convertor:main",
            "lw-manipulate-files=lw_misc.files_manipulators:main",
            "lw-unet-predict=lw_misc.predict:main",
        ],
    },
)