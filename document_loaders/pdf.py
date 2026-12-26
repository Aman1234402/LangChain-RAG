from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

data = PyPDFLoader("GRU.pdf") # Single pdf with 5 pages only, no need to perform chunking
docs = data.load()

template = ChatPromptTemplate.from_messages(
    [("system", "you are a AI that summarizes the text"),
     ("human","{data}")]
)

model = ChatGroq(model="openai/gpt-oss-120b")

prompt = template.format_messages(data=docs[0])

result = model.invoke(prompt)

print(result.content)









#from langchain_community.document_loaders import PyPDFLoader

#data = PyPDFLoader("GRU.pdf")

#docs = data.load()

#print(docs[4])