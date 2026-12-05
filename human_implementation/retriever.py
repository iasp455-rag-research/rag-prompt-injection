#import from pdf_reader
from pdf_reader import read_pdf


# Loop through each document
def search_documents(documents,keyword):
    # Store matching documents here
    matches = []
    # Loop through each document
    for document in documents:

        # Check if the keyword appears in the document's text
        if keyword.lower() in document["text"].lower():

            # Add the matching document to the list
            matches.append(document)

    # Display matching documents
    return matches

if __name__ == "__main__":

    # documents
    documents = [
        {
            "name": "vpn_policy",
            "text": read_pdf("../dataset/experimental_documents/clean/vpn_access.pdf")
        },
        {
            "name": "dhcp_lease_history",
            "text": read_pdf("../dataset/experimental_documents/clean/dhcp_lease_history.pdf")
        }
    ]

    # Keyword we're searching for
    keyword = "dhcp"
    results = search_documents(documents, keyword)

    for result in results:
        print(result["name"])