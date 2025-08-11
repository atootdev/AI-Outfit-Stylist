import os
import pandas as pd
from openai import OpenAI
import numpy as np
import faiss
from dotenv import load_dotenv

load_dotenv()

df = pd.read_csv("clothing_catalog.csv")

client = OpenAI(
  api_key=os.environ.get("OPENAI_API_KEY")
)

def get_embedding(text):
    return client.embeddings.create(
        model="text-embedding-3-small", 
        input=text
    ).data[0].embedding

df["description"] = df.apply(lambda row: f"{row['name']} - {row['type']}", axis=1)
df["embedding"] = df["description"].apply(get_embedding)


dimension = len(df["embedding"][0])
index = faiss.IndexFlatL2(dimension)
index.add(np.array(df["embedding"].tolist()))

def search_clothing(query, top_k=5):
    query_embedding = get_embedding(query)
    distances, indices = index.search(np.array([query_embedding]), top_k)
    return df.iloc[indices[0]]

def generate_outfit(style, items_df):
    items_list = "\n".join([
        f"{row['name']} ({row['type']}) - ${row['price']} - {row['url']}"
        for _, row in items_df.iterrows()
    ])
    
    prompt = f"""
    You are a fashion stylist. Create a complete men's outfit in {style} style 
    using only the items below:

    {items_list}

    Provide the final outfit with product names and reasons for your choices.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content

def generate_outfit_with_images(style, items):
    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": f"Create a men's {style} outfit using only these items:"},
                *[
                    {"type": "image_url", "image_url": {"url": img_url}}
                    for img_url in items["image"].tolist()
                ]
            ]
        }
    ]
    
    response = client.chat.completions.create(
        model="gpt-4o",  # multimodal model
        messages=messages,
    )
    return response.choices[0].message.content


#outfit = generate_outfit("streetwear", search_clothing("streetwear", top_k=10))
outfit = generate_outfit_with_images("streetwear", df)
print(outfit)