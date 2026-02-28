'''from logic.step_1 import preprocess_image
from logic.step_2 import compute_gradient
from logic.step_3 import generate_disparity_map
from logic.step_4 import generate_dem
from logic.sun_model import simulate_sunlight_effect

shaded = simulate_sunlight_effect(cv2.imread(input_path))
cv2.imwrite("static/output/shaded.jpg", shaded)


class DEMProcessor:
    def run(self, input_path, output_path):
        img = preprocess_image(input_path)
        grad = compute_gradient(img)
        disp = generate_disparity_map(grad)
        generate_dem(disp, output_path)
import cv2
from logic.sun_model import simulate_sunlight_effect
from logic.gradient_map import compute_surface_gradients
from logic.depth_estimator import integrate_gradients, normalize_dem

class DEMProcessor:
    def run(self, input_path: str, output_path: str) -> None:
        # Read input lunar image
        image = cv2.imread(input_path)

        if image is None:
            raise FileNotFoundError(f"Could not read image: {input_path}")

        # Step 1: Simulate lighting from assumed sun position
        shaded_image = simulate_sunlight_effect(image)

        # Step 2: Compute surface slopes (∂z/∂x and ∂z/∂y)
        p, q = compute_surface_gradients(shaded_image)

        # Step 3: Integrate to get elevation map
        Z = integrate_gradients(p, q)

        # Normalize to save as image
        Z_normalized = normalize_dem(Z)

        # Save final DEM-styled image
        cv2.imwrite(output_path, Z_normalized)'''
'''import cv2
from logic.sun_model import simulate_sunlight_effect
from logic.gradient_map import compute_surface_gradients
from logic.depth_estimator import integrate_gradients, normalize_dem

class DEMProcessor:
    def run(self, input_path: str, output_dir: str) -> None:
        image = cv2.imread(input_path)

        if image is None:
            raise FileNotFoundError(f"Could not read image: {input_path}")

        # Step 1: Simulate sun effect
        shaded_image = simulate_sunlight_effect(image)

        # Step 2: Compute surface gradients
        p, q = compute_surface_gradients(shaded_image)

        # Step 3: Integrate to get elevation map
        Z = integrate_gradients(p, q)

        # --- NEW: Smooth elevation map to reduce noise ---
        Z_smoothed = cv2.GaussianBlur(Z, (5, 5), 0)

        # Step 4: Normalize and save grayscale DEM
        Z_gray = normalize_dem(Z_smoothed)
        cv2.imwrite(f"{output_dir}/gray_dem.png", Z_gray)

        # Step 5: Apply colormap and save colored DEM
        Z_color = cv2.applyColorMap(Z_gray, cv2.COLORMAP_JET)
        cv2.imwrite(f"{output_dir}/color_dem.png", Z_color)'''
'''import cv2
import numpy as np
import os

def generate_dem(input_path, output_dir):
    # Load the grayscale lunar image
    image = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)

    # Check if image is loaded
    if image is None:
        raise ValueError("Image not found or not a valid image.")

    # Resize for faster processing (optional)
    image = cv2.resize(image, (512, 512))

    # Apply Bilateral Filter to reduce noise while preserving edges
    dem_smooth = cv2.bilateralFilter(image, d=9, sigmaColor=75, sigmaSpace=75)

    # Clip extreme values to reduce outliers
    clipped = np.clip(dem_smooth, np.percentile(dem_smooth, 2), np.percentile(dem_smooth, 98))

    # Normalize to 0-255
    normalized = cv2.normalize(clipped, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    # Apply color map (Jet)
    colored_dem = cv2.applyColorMap(normalized, cv2.COLORMAP_JET)

    # Save outputs
    grayscale_output_path = os.path.join(output_dir, "grayscale_dem.png")
    color_output_path = os.path.join(output_dir, "color_mapped_dem.png")

    cv2.imwrite(grayscale_output_path, normalized)
    cv2.imwrite(color_output_path, colored_dem)

    return grayscale_output_path, color_output_path'''
import cv2
import numpy as np
from logic.sun_model import simulate_sunlight_effect
from logic.gradient_map import compute_surface_gradients
from logic.depth_estimator import integrate_gradients, normalize_dem

class DEMProcessor:
    def run(self, input_path: str, output_dir: str) -> None:
        image = cv2.imread(input_path)

        if image is None:
            raise FileNotFoundError(f"Could not read image: {input_path}")

        # Step 1: Simulate sun effect
        shaded_image = simulate_sunlight_effect(image)

        # Step 2: Compute surface gradients
        p, q = compute_surface_gradients(shaded_image)

        # Step 3: Integrate to get elevation map
        Z = integrate_gradients(p, q)

        # Step 4: Apply bilateral filter to reduce noise and preserve edges
        Z_filtered = cv2.bilateralFilter(Z.astype(np.float32), d=9, sigmaColor=75, sigmaSpace=75)

        # Step 5: Normalize and save grayscale DEM
        Z_gray = normalize_dem(Z_filtered)
        cv2.imwrite(f"{output_dir}/gray_dem.png", Z_gray)

        # Step 6: Apply colormap and save colored DEM
        Z_color = cv2.applyColorMap(Z_gray, cv2.COLORMAP_JET)
        cv2.imwrite(f"{output_dir}/color_dem.png", Z_color)



