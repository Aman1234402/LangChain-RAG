from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()

from langchain_core.documents import Document

docs = [
    Document(
        page_content="Python is widely used in Artificial Intelligence",
        metadata={"source": "AI_book"}
    ),
    Document(
        page_content="Pandas is used for data analysis in Python",
        metadata={"source": "DataScience_book"}
    ),
    Document(
        page_content="Neural netorks are used in deep learning",
        metadata={"source": "DL_book"}
    )
]


vectorstore = Chroma.from_documents(
    documents = docs,
    persist_directory="chroma-db",
)

result = vectorstore.similarity_search("what is used for data analysis?", k=2)

for r in result:
    print(r.page_content)
    print(r.metadata)

retriver = vectorstore.as_retriever()

docs = retriver.invoke("Explain deep learning")

for d in docs:
    print(d.page_content)
    