# Image Generation Tool using Pillow (PIL)
from PIL import Image, ImageDraw
import os

def generate_banner(prompt_text, output_path="generated_image.png"):
    width, height = 800, 600
    image = Image.new("RGB", (width, height), color=(20, 24, 33))
    draw = ImageDraw.Draw(image)
    
    # Draw nature/forest theme background
    draw.rectangle([0, 450, width, height], fill=(34, 139, 34))
    for x in range(100, width - 100, 150):
        draw.polygon([(x, 450), (x - 40, 250), (x + 40, 250)], fill=(0, 100, 0))
    
    # Draw text box
    draw.rectangle([50, 50, width - 50, 150], fill=(0, 0, 0), outline=(255, 255, 255), width=2)
    draw.text((70, 80), f"Prompt: {prompt_text}", fill=(255, 255, 255))
    draw.text((70, 110), "Generated via Hooshai Image Tool", fill=(0, 255, 127))
    
    image.save(output_path)
    print(f"Image saved successfully to {output_path}")

if __name__ == "__main__":
    generate_banner("a girl standing in the middle of a forest")
