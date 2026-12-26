# Second Step for any pdf is chunking

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

data = PyPDFLoader('GRU.pdf')
docs = data.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100, 
    chunk_overlap=10
)
chunks = splitter.split_documents(docs)

print(chunks[0].page_content)


