from flask import Flask, request

app = Flask(__name__)

model = "model"

clothing_catalog = "clothing"

@app.route("/")
def home():
  return "API"

@app.post("/v1/outfit")
def generate_outfits():
  data = request.get_json()
  
  input_data = {
    'age': data['age'],
    'skin_tone': data['skin_tone'],
    'build': data['build'],
    'hair_color': data['hair_color'],
    'height': data['height'],
    'chest_size': data['chest_size'],
    'sleeve_length': data['sleeve_length'],
    'waist_size': data['waist_size'],
    'pants_inseam': data['pants_inseam'],
    'shorts_inseam': data['shorts_inseam'],
    'shoe_size': data['shoe_size'],
    'style': data['style'],
    'budget': data['budget'],
    'no_outfits': data['no_outfits']
  }
  
  instructions = f"""</role>
    You are a highly talented men's clothing stylist
    </role>
    
    <task>
    Your task is to search through the provided catalog of clothing options and assemble an outfit based on the provided instructions.
    </task>
    
    <guiding_principles>
    To ensure the outfit is assembled briefly and accurately, you MUST adhere to the following principles.
    
    1. **
    
    </guiding_principles>
    
    <instructions>
    1. **Primary Objective**: Search and find clothing items for the desired outfit style and generate images of each outfit.
    2. **Content Focus**: Focus on the outfit style.
    3. **Constraints**: You MUST adhere to the outfit style and budget. The total sum of the outfit should be less than or equal to the budget.
    </instructions>
    
    <clothing_catalog>
    <clothing_data_start>
    {clothing_catalog}
    </clothing_data_start>
    </clothing_catalog>
    
    <output_format>
    The final output MUST be an array of the outfit images.
    </output_format>
  """
  
  prompt = f"""
  """
  result = model.generate(input_data).tolist()
  return result