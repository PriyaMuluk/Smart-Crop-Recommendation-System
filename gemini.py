import google.generativeai as genai

def get_recommendation(soil_data, weather_data):
    genai.configure(api_key="AIzaSyCsUTrZSKiGCT8yk9ZYvfFUxInoLOqBd1U")
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    Soil: N={soil_data['N']}, P={soil_data['P']}, K={soil_data['K']}, pH={soil_data['pH']}.
    Weather: Temp={weather_data['temperature']}°C, Humidity={weather_data['humidity']}%, Rainfall={weather_data['rainfall']}mm.
    Recommend 1-2 crops and 2-3 fertilizers. Format: Crop: [name] | Reason: [brief] | Fertilizers: [list]
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return "Crop: Rice | Reason: Default recommendation | Fertilizers: Urea, DAP"