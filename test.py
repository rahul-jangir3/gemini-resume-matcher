import google.generativeai as genai

genai.configure(api_key="AIzaSyCWcrdYV6_SqiRLmDaaSMYk96dQy7tTNC0")

model = genai.GenerativeModel("gemini-1.5-flash")
resp = model.generate_content("Hello Gemini! Just testing.")
print(resp.text)
