import re
from document_verification.ocr import download_image, extract_text
from document_verification.rules import check_blur, check_exposure, detect_edge_noise

def verify_document(data):
    """
    Verifies uploaded documents for Driver, Conductor, and Mechanic.
    Performs OCR, image quality checks, and returns JSON.
    """
    # 1️⃣ Download image
    image = download_image(data.get("document_url", ""))
    if image is None:
        return {
            "document_type": data.get("document_type", "unknown"),
            "valid": False,
            "confidence": 0.0,
            "extracted_fields": {},
            "flags": ["failed_to_download_image"]
        }

    # 2️⃣ Extract text
    text = extract_text(image)

    # 3️⃣ Image quality & fraud checks
    flags = []
    if check_blur(image):
        flags.append("blurred_image")
    exposure_flag = check_exposure(image)
    if exposure_flag:
        flags.append(exposure_flag)
    if detect_edge_noise(image):
        flags.append("possible_tampering")

    doc_type = data.get("document_type", "").lower()

    # ---------- DRIVER ----------
    if doc_type == "driving_license":
        license_match = re.search(r"[A-Z]{2}\d{2}\s?\d+", text)
        return {
            "document_type": "driving_license",
            "valid": len(flags) == 0,
            "confidence": 0.93 if len(flags) == 0 else 0.6,
            "extracted_fields": {
                "name": None,
                "license_number": license_match.group() if license_match else None,
                "expiry_date": None
            },
            "flags": flags
        }

    # ---------- CONDUCTOR ----------
    if doc_type == "education_certificate":
        qualification = "Unknown"
        if "10" in text:
            qualification = "10th Pass"
        elif "12" in text:
            qualification = "12th Pass"
        return {
            "document_type": "education_certificate",
            "valid": len(flags) == 0,
            "confidence": 0.88,
            "extracted_fields": {
                "name": None,
                "qualification": qualification
            },
            "flags": flags
        }

    # ---------- MECHANIC ----------
    if doc_type == "iti_certificate":
        trade = "Unknown"
        if "diesel" in text.lower():
            trade = "Diesel Mechanic"
        elif "electric" in text.lower():
            trade = "Electrician"
        return {
            "document_type": "iti_certificate",
            "valid": len(flags) == 0,
            "confidence": 0.90,
            "extracted_fields": {
                "name": None,
                "trade": trade
            },
            "flags": flags
        }

    # ---------- UNSUPPORTED ----------
    return {
        "document_type": doc_type,
        "valid": False,
        "confidence": 0.0,
        "extracted_fields": {},
        "flags": ["unsupported_document"]
    }
