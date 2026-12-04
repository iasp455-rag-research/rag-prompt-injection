# import all components
from pdf_reader import read_pdf
from retriever import search_documents
from generator import generate_answer


from pdf_reader import read_pdf
from retriever import search_documents
from generator import generate_answer

# Step 1: Load our documents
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

# Ask an employee question
question = "Is MFA required for VPN access?"

# Step 3: Retrieve relevant documents
# Call search_documents() using documents and question
keyword = "vpn"
results = search_documents(documents, keyword)
# Combine the retrieved documents into context
context = ""
for document in results:
    context += document["text"] + "\n\n"

# Step 5: Generate an answer
answer = generate_answer(question, context)
print(answer)
