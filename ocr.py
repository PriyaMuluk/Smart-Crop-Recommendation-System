from PIL import Image
import pytesseract
import re

# Set Tesseract path explicitly
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_soil_data(file):
    # Check if file is a Flask file object or a string path
    if hasattr(file, 'save'):
        file.save('temp_report.png')
        image_path = 'temp_report.png'
    else:
        image_path = file  # Assume file is a path string for testing

    try:
        text = pytesseract.image_to_string(Image.open(image_path))
        npk_pattern = r"Nitrogen:?\s*(\d+\.?\d*)\s*Phosphorus:?\s*(\d+\.?\d*)\s*Potassium:?\s*(\d+\.?\d*)"
        ph_pattern = r"pH:?\s*(\d+\.?\d*)"
        npk_match = re.search(npk_pattern, text, re.IGNORECASE)
        ph_match = re.search(ph_pattern, text, re.IGNORECASE)
        
        return {
            "N": float(npk_match.group(1)) if npk_match else 0.0,
            "P": float(npk_match.group(2)) if npk_match else 0.0,
            "K": float(npk_match.group(3)) if npk_match else 0.0,
            "pH": float(ph_match.group(1)) if ph_match else 7.0
        }
    except Exception as e:
        print(f"OCR Error: {str(e)}")
        return {"N": 0.0, "P": 0.0, "K": 0.0, "pH": 7.0}

if __name__ == '__main__':
    # Test with a sample image
    print(extract_soil_data('test_report.png'))