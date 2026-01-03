import os
from PIL import Image

def decode_image(img_path):
    img = Image.open(img_path).convert('RGB')
    binary_data = ""
    pixels = img.load()
    
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            r, g, b = pixels[x, y]
            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)
            
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_text = ""
    
    for byte in all_bytes:
        if byte == "11111111": 
            break
        decoded_text += chr(int(byte, 2))
        
    return decoded_text

script_dir = os.path.dirname(__file__)
secret_file = os.path.join(script_dir, "encoded_dog.png")

print("--- Searching for hidden text... ---")
try:
    message = decode_image(secret_file)
    print(f"Hidden message found: {message}")
except FileNotFoundError:
    print("Error: The file 'encoded_dog.png' was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")