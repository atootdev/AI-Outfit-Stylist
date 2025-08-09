import io
import base64
import requests
import streamlit as st
from PIL import Image

st.subheader("AI Outfit Generator")

#url_dev = os.environ.get('DEV_URL')
#url_prod = os.environ.get('PROD_URL')

url_dev = "http://127.0.0.1:5000/"

# Input fields for user information
age = st.number_input("Input your age")
skin_tone = st.selectbox("Select your skin tone", ['White','Black','Brown'])
build = st.selectbox("Select your body build size", ['Skinny','Average','Muscular','Large'])
hair_color = st.selectbox("Select your hair color", ['Grey','Black','Brown','Blonde','None'])
height = st.selectbox("Selec if you're Regular or Tall (above 6')", ['Regular','Tall'])
chest_size = st.selectbox("Select your chest size in inches", [30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56])
sleeve_length = st.selectbox("Select your sleeve length in inches", [25, 25.5, 26, 26.5, 27])
waist_size = st.selectbox("Select your waist size in inches", [24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 44, 48, 50])
pants_inseam = st.selectbox("Select your pants inseam size in inches", [30, 32, 34, 36, 38, 40])
shorts_inseam = st.selectbox("Select your shorts size in inches", [5, 7, 9, 11])
shoe_size = st.selectbox("Select your shoes size", [7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5, 11, 11.5, 12, 12.5, 13, 14])
style = st.selectbox("Select your outfit styke", ['Casual', 'Business Casual', 'Formal', 'Streetwear', 'Athleisure', 'Seasonal'])
budget = st.number_input("Input your budget", value=50.00, step=0.01, format="%.2f")
no_outfits = st.number_input("Input the number of outfits you want generated, max=5")


user_data = {
    'age': age,
    'skin_tone': skin_tone,
    'build': build,
    'hair_color': hair_color,
    'height': height,
    'chest_size': chest_size,
    'sleeve_length': sleeve_length,
    'waist_size': waist_size,
    'pants_inseam': pants_inseam,
    'shorts_inseam': shorts_inseam,
    'shoe_size': shoe_size,
    'style': style,
    'budget': budget,
    'no_outfits': no_outfits
}

if st.button("Generate Outfits", type='primary'):
  response = requests.post(url_dev + "v1/outfit", json=user_data)
  if response.status_code == 200:
    images_info = response.json()
    #images = result['images']
    #items = result['items']
    for img_info in images_info:
            img_bytes = base64.b64decode(img_info["data"])
            img = Image.open(io.BytesIO(img_bytes))
            st.image(img, caption="Outfit", use_column_width=True)
  else:
    st.error("Error")