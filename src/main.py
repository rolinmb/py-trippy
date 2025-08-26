import numpy as np
from PIL import Image
import noise
import random

def generate_trippy_image(width=1024, height=1024, scale=0.01, octaves=6, persistence=0.5, lacunarity=2.0):
    """
    Generate a trippy Perlin noise image with psychedelic colors.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Random offsets for variation
    x_offset = random.uniform(0, 1000)
    y_offset = random.uniform(0, 1000)

    for y in range(height):
        for x in range(width):
            # Generate noise value
            nx = x * scale + x_offset
            ny = y * scale + y_offset
            val = noise.pnoise2(nx, ny, octaves=octaves, persistence=persistence, lacunarity=lacunarity, repeatx=1024, repeaty=1024, base=0)
            
            # Normalize value to 0-1
            normalized = (val + 1) / 2

            # Map to trippy color scheme
            r = int(255 * abs(np.sin(normalized * np.pi * 2)))
            g = int(255 * abs(np.cos(normalized * np.pi * 4)))
            b = int(255 * abs(np.sin(normalized * np.pi * 6)))

            img[y, x] = (r, g, b)

    return Image.fromarray(img)

if __name__ == "__main__":
    # Generate and save trippy image
    image = generate_trippy_image(width=800, height=800, scale=0.01)
    image.show()  # Opens in your default image viewer
    image.save("trippy_image.png")