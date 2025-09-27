# RaspTank Pro Sensor & Image Analysis

## Overview
This repository contains Python scripts and resources for testing sensors, extracting and filtering image contours, and integrating Blender 3D workflows for the RaspTank Pro robot. It supports sensor data acquisition, image feature analysis, and digital twin related tasks.

## Directory Structure
- `rasptank_env/` — Environment setup and sensor test configurations

## Main Files
- `blender.py` — Automation script for Blender operations
- `blender_log.txt` — Log file for Blender processing
- `contours.json` — Extracted contour data in JSON format
- `contours_imported.blend` / `contours_imported.blend1` — Blender project files for 3D contour visualization
- `contours_output.jpg` / `edges_output.jpg` / `filtered_contours.jpg` — Images showing processed contours and edges
- `extract_contours.py` — Contour extraction from images
- `filter_contours.py` — Filtering contours based on custom criteria
- `image_feature.py` — Image feature extraction script
- `sensor_test.py` — Sensor hardware testing program
- `image.png` — Sample/test input image
- `notepad.txt` — Documentation and notes

## Setup

Make sure Python 3.7+ is installed. Install required packages:  
pip install -r requirements.txt

## Usage

- Run sensor hardware test:  
python sensor_test.py


- Extract contours from an image:  
python extract_contours.py --input image.png

- Extract image features:  
python image_feature.py --input image.png

## Outputs

- Processed images saved in the project directory as JPG/PNG
- Blender project files for 3D visualization of contours

## Notes

- Refer to `notepad.txt` for explanations and additional notes on script usage.

## Contributing

Contributions and bug reports are welcome. Please provide clear issue descriptions and submit pull requests with detailed changes.

## License

[Educational Purpose, Free to use]

## Contact

Author: [Sium Bin Noor]  
Email: [siumbinnoor@gmail.com]


