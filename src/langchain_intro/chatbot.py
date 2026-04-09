from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain.agents import create_agent
from langchain_core.tools import Tool
from langchain_classic import hub
from create_retriever import get_retriever
from tools import get_current_wait_time
import dotenv

dotenv.load_dotenv()

retriever = get_retriever()
output_parser = StrOutputParser()

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

chat_model = ChatOpenAI(
    model="openai/gpt-3.5-turbo",
    temperature=0
)





prompt = ChatPromptTemplate.from_messages([
    ("system", """Your job is to use patient
    reviews to answer questions about their experience at a
    hospital. Use the following context to answer questions.
    Be as detailed as possible, but don't make up any information
    that's not from the context. If you don't know an answer, say
    you don't know.\n\n{context}"""),
    ("human", "{question}")
])


review_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | chat_model
    | StrOutputParser()
)

#definindo os tools para o agente
tools = [
    Tool(
        name="Reviews",
        func= review_chain.invoke,
        description="""Use for questions about patient reviews,
        experiences, satisfaction, complaints, or feedback."""
    ),
    Tool(
        name="Waits",
        func=get_current_wait_time,
        description="""Use for current hospital wait times.
Available hospitals: Hospital A, Hospital B, Hospital C.
Input must match exactly one of the available hospitals."""
    ),
]


agent = create_agent(
    model=chat_model,
    tools=tools,
   system_prompt="""You are a helpful assistant.Use tools when necessary:
   - Reviews for patient experiences
   - Waits for hospital wait times"""
)


response = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is the current wait time at hospital C?"}
    ]
})

print(response["messages"][-1].content)