import os
from PIL import Image

def text_to_bin(text):
    return ''.join(format(ord(i), '08b') for i in text)

def encode_image(img_path, secret_data, output_path):
    img = Image.open(img_path).convert('RGB')
    binary_data = text_to_bin(secret_data) + '1111111111111110'
    data_index = 0
    pixels = img.load()
    
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            r, g, b = pixels[x, y]
            if data_index < len(binary_data):
                r = r & ~1 | int(binary_data[data_index])
                data_index += 1
            if data_index < len(binary_data):
                g = g & ~1 | int(binary_data[data_index])
                data_index += 1
            if data_index < len(binary_data):
                b = b & ~1 | int(binary_data[data_index])
                data_index += 1
            pixels[x, y] = (r, g, b)
            if data_index >= len(binary_data):
                break
        if data_index >= len(binary_data):
            break
    img.save(output_path, "PNG")
    return output_path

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
input_file = os.path.join(script_dir, "dog.jpg")
output_file = os.path.join(script_dir, "encoded_dog.png")

secret_msg = "CRYPTIC_IMAGE_2026"

try:
    encode_image(input_file, secret_msg, output_file)
    print(f"Success! Saved to: {output_file}")
    print(f"Decoded Message: {decode_image(output_file)}")
except Exception as e:
    print(f"Error: {e}")