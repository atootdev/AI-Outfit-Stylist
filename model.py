from openai import OpenAI
import base64

client = OpenAI()

def get_text_response(
  messages: list,
):
  response = client.responses.create(
    model="gpt-5",
    input=messages
)

  return response.output_text

def get_image_response(
  messages: list,
):
  response = client.responses.create(
    model="gpt-5",
    input=messages,
    tools=[{"type": "image_generation"}],
)
  # Save the image to a file
  image_data = [
      output.result
      for output in response.output
      if output.type == "image_generation_call"
  ]
    
  return image_data
  