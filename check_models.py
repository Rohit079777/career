import google.generativeai as genai

genai.configure(api_key="AIzaSyD9dsvcj0PeDtubOS1-XG62wMj9cfVbwo0")

for model in genai.list_models():
    if "generateContent" in model.supported_generation_methods:
        print(model.name)