from flask import Flask, request, jsonify
import pandas as pd
from test_model import get_image_response, get_text_response

app = Flask(__name__)

model = "model"

clothing_catalog = pd.read_csv("clothing_catalog.csv")

@app.route("/")
def home():
  return "API"

@app.post("/v1/outfit")
def generate_outfits():
  data = request.get_json()
  
  input_data = {
    'age': data['age'],
    'skin_tone': data['skin_tone'],
    'physical_build': data['build'],
    'hair_color': data['hair_color'],
    'height': data['height'],
    'chest_size': data['chest_size'],
    'sleeve_length': data['sleeve_length'],
    'waist_size': data['waist_size'],
    'pants_inseam': data['pants_inseam'],
    'shorts_inseam': data['shorts_inseam'],
    'shoe_size': data['shoe_size'],
    'outfit_style': data['style'],
    'budget_per_outfit': data['budget'],
    'number_of_outfits_to_generate': data['no_outfits']
  }
  
  instructions = f"""</role>
    You are a highly talented men's clothing stylist.
    </role>
    
    <task>
    Your task is to search through the provided catalog of clothing options and assemble an outfit based on the provided input data {input_data}.
    </task>
    
    <instructions>
    1. **Primary Objective**: Search and find clothing items from the clothing catalog for the desired outfit style of each outfit and provide a report with the provided response format.
    2. **Content Focus**: Focus on the outfit style and find clothing items that best match the desired style.
    3. **Constraints**: You MUST adhere to the outfit style and budget. The total sum of an outfit should be less than or equal to the budget. You must also use the person's physical description to find the right size for each item.
    </instructions>
    
    <clothing_catalog>
    <clothing_data_start>
    {clothing_catalog}
    </clothing_data_start>
    </clothing_catalog>
    
    <output_format>
    The final output MUST include the following:
    
    1. Person's physical description (age, skin tone, hair color, eye color, build)
    2. A list of outfits with the clothing id's associated with each clothing item used for the outfit.
    
    Example:
    Person has white skin, is middle aged, has black hair, blue eyes, and is average build.
    Outfit 1: id_01, id_03, id_05, id_10
    Outfit 2: id_203, id_22, id_98, id_302, id_91
    </output_format>
  """

  message = [
    {
      "role": "system",
      "content": [
        {
          "type": "text",
          "text": instructions
        }
      ]
    },
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "create outfit summary"
        }
      ]
    }
  ]
  
  outfit_summary = get_text_response(
    messages=message,
  )
  
  instructions_02 = f"""<role>
  You are an clothing outfit image generator.
  </role>
  
  <task>
  Your task is to use the outfit summary {outfit_summary} and generate outfit images using the person's physical description as the person in the image, and each clothing item in the summary for each outfit.
  The summary will contain clothing id's which can be found in the clothing catalog {clothing_catalog}.
  Use the clothing id's to find the clothing image for each outfit and assemble them correctly and accurately.
  You MUST represent the clothing item exactly as the image, no modifications.
  Output the response in an array of images.
  """
  
  message_02 = [
    {
      "role": "system",
      "content": [
        {
          "type": "text",
          "text": instructions_02
        }
      ]
    },
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "create images for the outfits"
        }
      ]
    }
  ]
  outfits = get_image_response(
    messages=message_02,
  )
  
  return jsonify(outfits)

# Run the Flask app in debug mode
if __name__ == '__main__':
    app.run(debug=True)