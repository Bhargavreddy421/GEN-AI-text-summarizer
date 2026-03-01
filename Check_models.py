import google.generativeai as genai
import os

# Configure the API key (either hardcoded or via environment variable)
genai.configure(api_key="AIzaSyCzHHjTQPLlWdcUzmkTJQb_sGSYbM1_EOo")  # or use os.getenv("GOOGLE_API_KEY")

print("Listing available models that support generateContent:")

try:
    found_gemini_pro = False
    for m in genai.list_models():
        if "generateContent" in m.supported_generation_methods:
            print(f"  Model Name: {m.name}")
            if m.name == "models/gemini-pro":
                found_gemini_pro = True

    if not found_gemini_pro:
        print("\nWARNING: 'models/gemini-pro' was not found among the models supporting generateContent.")
        print("This could be due to regional availability or API key permissions.")
        print("Consider using another model name if listed above (e.g., 'models/gemini-pro-vision' if you intend to use vision features, or check for other text-only models).")

except Exception as e:
    print(f"An error occurred while listing models: {e}")
    print("Please ensure your API key is correct and you have network connectivity.")
