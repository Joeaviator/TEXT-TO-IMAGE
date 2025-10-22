from config import HF_KEY
import os
import requests
from PIL import Image
from io import BytesIO

API = "https://huggingface.co/stabilityai/stable-diffusion-3-medium-diffusers"

def generate_image(prompt: str) -> Image.Image:
    headers = {"Authorization": f"Bearer {HF_KEY}"}
    payload = {"inputs": prompt}
    try:
        response = requests.post(API, headers=headers, json=payload)
        response.raise_for_status()
        if 'image' in response.headers.get('Content-Type', ''):
            return Image.open(BytesIO(response.content))
        else:
            print("Response does not contain an image")
            return None
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def main():
    print("Welcome to the Image Generator")
    print("Type 'exit' to quit the application")
    while True:
        prompt = input("Enter your prompt: ").strip()
        if prompt.lower() == "exit":
            print("Exiting....")
            break
        print("Generating Image, Please wait 🕧⌛⌚🕰️")
        image = generate_image(prompt)
        if image:
            image.show()
            save_option = input("Do you want to save this image? (yes/no): ").strip().lower()
            if save_option == "yes":
                file_name = input("Enter a name for the image file (without extension): ").strip() or "generated_image"
                file_name = "".join(c for c in file_name if c.isalnum() or c in ('_', '-')).rstrip()
                image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png\n")
        else:
            print("Failed to fetch image.\n")

if __name__ == "__main__":
    main()
