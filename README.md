# lunar_dem_generator
#  Lunar Digital Elevation Model (DEM) Generator

A real-time web application that generates grayscale and color Digital Elevation Models (DEMs) from single grayscale lunar images using the shape-from-shading technique, also known as **Photoclinometry**. This technique is inspired by ISRO’s Challenge #11 from the Bhartiya Antariksh Hackathon 2025:  
**“Novel method to detect landslides & boulders on the Moon using Chandrayaan images.”**

This tool processes a single 2D lunar surface image and estimates terrain elevation by simulating sunlight interaction, calculating image gradients, integrating them into elevation maps, and visualizing the output in both grayscale and color-mapped DEM formats. It is ideal for rapid lunar surface analysis without needing stereo or LiDAR data.


##  Features

- Upload grayscale lunar surface images
- Simulate solar illumination and shading effects
- Compute surface gradients using Sobel filters
- Integrate gradients to estimate terrain elevation
- Apply bilateral filtering for noise reduction
- Generate both:
  - Grayscale DEM
  - Color-mapped DEM (OpenCV colormap)
- Real-time results in a simple Flask web interface


##  How to Run Locally

1. Clone the repository:
   ``` bash
   
   git clone https://github.com/your-username/lunar-dem-generator.git
   cd lunar-dem-generator
   
3. Install Dependencies: pip install -r requirements.txt
4. Run the Flask app: python app.py


# Directory Structure
lunar-dem-generator/
│
├── app.py                    # Flask app entry point
├── processor.py              # Main processing pipeline
├── requirements.txt          # Python dependencies
│
├── logic/
│   ├── sun_model.py          # Simulates solar shading
│   ├── gradient_map.py       # Computes surface gradients
│   ├── depth_estimator.py    # Integrates gradients to DEM
│   └── reflectance.py        # Optional reflectance model
│
├── utils/
│   └── visualization.py      # DEM plotting and color mapping
│
├── templates/
│   └── index.html            # Web frontend layout (Flask)
│
├── static/
│   ├── input/                # Uploaded lunar images
│   └── output/               # Generated DEM images

# Technologies Used
-Python
-OpenCV
-NumPy
-Flask
-HTML/CSS
-Render (for deployment)

# Real-World Application
This project aims to support lunar terrain mapping and hazard detection by enabling fast generation of Digital Elevation Models using only single grayscale images. This is especially useful for missions with limited imaging resources, and for real-time site analysis after landing.

# Author
Abdul Rahiman
Aspiring Data Engineer | Python Developer | ISRO Hackathon Participant
