import easyocr

# Load EasyOCR model once
reader = easyocr.Reader(['en'])

def extract_text(image_path):

    # Read text from image
    result = reader.readtext(image_path)

    # Combine detected words into one string
    text = " ".join([r[1] for r in result])

    return text




