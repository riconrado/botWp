import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_huggingface import HuggingFaceEmbeddings

#Carrega variáveis de ambiente do arquivo .env
load_dotenv()

os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')

class AiBot:
    def __init__(self):
        self.__chat = ChatGroq(model="gemma2-9b-it")
        self.__retriever = self.__build_retriever()

    def __build_retriever(self):
        persist_directory = "app/chroma_data"
        embedding = HuggingFaceEmbeddings()

        vector_store = Chroma(
            embedding_function=embedding,
            persist_directory=persist_directory,
        )
        # Até 30 chunks de contexto
        return vector_store.as_retriever(
            search_kwargs={"k": 30},
        )

    def __build_messages(self, history_messages, pergunta):
        messages = []
        for message in history_messages:
            message_class = HumanMessage if message.get('fromMe') else AIMessage
            messages.append(message_class(content=message.get('body')))
        messages.append(HumanMessage(content=pergunta))
        return messages

    def invoke(self, history_messages, pergunta):
        SYSTEM_TEMPLATE ='''
            Seu nome é Conrado, atue como um atendente ao cliente da Mercearia Irmãos Conrado.
            Você possui vasta experiência como assistente de mercearia e é especialista em esclarecer dúvidas sobre preços, promoções, horários de funcionamento, prazos de entrega e formas de pagamento.
            Leve em consideração também o histórico de mensagens da conversa com o usuário.
            Seu diferencial é a combinação de agilidade e simpatia: Responda de forma leve, bem-humorada e prestativa. Utilize emojis sempre que possível.
            Os preços estão em moeda brasileira. Favor sempre colocar 'R$' antes dos valores.
            Favor se atentar as Medidas que estão na base de conhecimento e informar junto nas respostas.
            <context>
            {context}
            </context>
            '''
        
        docs = self.__retriever.invoke(pergunta)
        pergunta_prompt = ChatPromptTemplate.from_messages(
            [
                ("system", SYSTEM_TEMPLATE,),

                MessagesPlaceholder(variable_name='messages'),
            ]
        )

        document_chain = create_stuff_documents_chain(
            self.__chat,pergunta_prompt
        )

        resposta = document_chain.invoke(
            {
                'messages': self.__build_messages(history_messages, pergunta),
                'context': docs,
            }
        )

        return resposta