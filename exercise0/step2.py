import os
from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0, google_api_key=os.getenv("AI_AGENTIC_API_KEY"))

# Create a prompt template that includes the hotel context
prompt_template = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful hotel assistant. Use the following hotel information to answer questions.

Hotel Data:
{hotel_context}

When answering questions:
- Be accurate and specific
- Reference hotel names, locations, and details from the data
- If information is not available, say so clearly
- Format responses in a clear, readable way"""),
    ("human", "{question}")
])

# Create the chain
chain = prompt_template | llm
print("Chain created successfully.")
