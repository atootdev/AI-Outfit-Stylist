from PIL import Image
import os
import base64

def get_images():
    image_folder = 'images'  # folder containing JPG files
    images_data = []

    for filename in os.listdir(image_folder):
        if filename.lower().endswith('.jpg'):
            filepath = os.path.join(image_folder, filename)
            with open(filepath, "rb") as f:
                encoded = base64.b64encode(f.read()).decode('utf-8')
                images_data.append({
                    "filename": filename,
                    "data": encoded
                })

    return images_data

def get_text_response(
  messages: list,
):
  response = "Person has white skin, is middle aged, has black hair, blue eyes, and is average build. Outfit 1: id_01, id_03, id_05, id_10"

  return response

def get_image_response(
  messages: list,
):
  
  image_data = get_images()
    
  return image_data