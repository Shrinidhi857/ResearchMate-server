import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI
from langchainhub import Client

hub = Client()

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def asking_llm(retriever, userQuestion):
    prompt = hub.pull("rlm/rag-prompt")

    model_name = os.getenv("GEMINI_MODEL") or "gemini-2.5-flash"
    model = ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0
    )

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | model
        | StrOutputParser()
    )

    return rag_chain.invoke(userQuestion)
