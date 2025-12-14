from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

from .search import search_document

def chat(user_question: str) -> str:
     
    template = PromptTemplate(
        input_variables=["context", "question"],
        template="""
            CONTEXTO:
            {context}

            REGRAS:
            - Responda somente com base no CONTEXTO.
            - Se a informação não estiver explicitamente no CONTEXTO,
            responda:
            "Não tenho informações necessárias para responder sua
            pergunta."
            - Nunca invente ou use conhecimento externo.
            - Nunca produza opiniões ou interpretações além do que está
            escrito.

            EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
            Pergunta: "Qual é a capital da França?"
            Resposta: "Não tenho informações necessárias para responder
            sua pergunta."
            Pergunta: "Quantos clientes temos em 2024?"
            Resposta: "Não tenho informações necessárias para responder
            sua pergunta."
            Pergunta: "Você acha isso bom ou ruim?"

            Resposta: "Não tenho informações necessárias para responder
            sua pergunta."
            PERGUNTA DO USUÁRIO:
            {question}

            RESPONDA A "PERGUNTA DO USUÁRIO" DE FORMA AMIGAVEL
        """
    )

    context = search_document(question=user_question)

    chat = ChatOpenAI(model="gpt-5-nano", temperature=0)

    chain = template | chat | StrOutputParser()

    result = chain.invoke({"context": context, "question": user_question})

    return result