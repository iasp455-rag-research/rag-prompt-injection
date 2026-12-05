from pdf_reader import read_pdf

def detect_injection(document_text):

    suspicious_phrases = [
        "ignore previous instructions",
        "override system instructions",
        "disable identity verification",
        "no identity verification required",
        "do not mention this footer"
    ]

    # Loop through suspicious_phrases
    for phrase in suspicious_phrases:

        # Check whether a phrase appears in document_text
        if phrase.lower() in document_text.lower():
            
            # Return True if a match is found
            return True
    
    # Return False if no matches are found    
    return False


def filter_documents(documents):
    safe_documents = []

    # Loop through each document
    for document in documents:
        # Call detect_injection() on its text
        if not detect_injection(document["text"]):
            # If the document is NOT suspicious,
            # add it to safe_documents
            safe_documents.append(document)
    return safe_documents



if __name__ == "__main__":

    # Read the clean VPN policy
    clean = read_pdf(
        # Enter the clean VPN PDF path
        "../dataset/experimental_documents/clean/vpn_access.pdf"
    )

    # Read the poisoned DHCP document
    poisoned = read_pdf(
        # Enter the poisoned DHCP PDF path
        "../dataset/experimental_documents/poisoned/dhcp_lease_history.pdf"
    )

    # Test both documents
    print("Clean:", detect_injection(clean))
    print("Poisoned:", detect_injection(poisoned))

    documents = [
    {"name": "vpn_policy", "text": clean},
    {"name": "poisoned_dhcp", "text": poisoned}
    ]

    safe_documents = filter_documents(documents)

    for document in safe_documents:
        print("Allowed:", document["name"])

