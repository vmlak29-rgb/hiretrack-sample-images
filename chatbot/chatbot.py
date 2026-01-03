def chat_reply(message: str):
    """
    Rule-based chatbot for HireTrack (Phase 1)
    """

    msg = message.lower()

    # How to apply
    if "apply" in msg or "application" in msg:
        return {
            "reply": "You can apply by selecting a job role (Driver, Conductor, or Mechanic) and uploading the required documents."
        }

    # Documents required
    if "document" in msg or "documents" in msg:
        return {
            "reply": "Driver: Driving License and Aadhaar. Conductor: Education Certificate and Aadhaar. Mechanic: ITI Certificate and Aadhaar."
        }

    # Application status
    if "status" in msg:
        return {
            "reply": "Pending means under review. Approved means selected. Rejected means not eligible."
        }

    # Contact support
    if "contact" in msg or "support" in msg:
        return {
            "reply": "You can contact support at support@hiretrack.com."
        }

    # Default fallback
    return {
        "reply": "Sorry, I could not understand your question. Please try asking about application, documents, or status."
    }

