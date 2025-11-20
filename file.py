import google.generativeai as genai
genai.configure(api_key="AIzaSyDV2RMFJEHFF3BZ3f_cS0KBHJb9rqqj4Og")

for m in genai.list_models():
    print(m.name)
