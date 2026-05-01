from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

#Load the document
menu_loader = TextLoader("data/menu.txt")
policies_loader = TextLoader("data/policies.txt")

documents = menu_loader.load() + policies_loader.load()

#Split the document into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=40)

docs = splitter.split_documents(documents)

#embeddings
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

#Create the vector store
db = FAISS.from_documents(docs, embeddings)

#Save the vector store to disk
db.save_local("faiss_index")

print(" Data indexed successfully")