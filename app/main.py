from langchain_community.chat_models import ChatOllama
from langchain.chains import ConversationChain
from langchain.memory import ConversationSummaryBufferMemory
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
from dotenv import load_dotenv
import os

load_dotenv()  # Carrega variáveis de ambiente do arquivo .env


MODEL_NAME = os.getenv("OLLAMA_MODEL", "gpt-oss:20b")
HOST   = os.getenv("OLLAMA_HOST", "http://localhost:11434")
MAX_TOKENS = int(os.getenv("MAX_HISTORY_TOKENS", 4096))
TEMP       = float(os.getenv("TEMP", 0.7))

print(HOST)            

llm_stream   = ChatOllama(model=MODEL_NAME, base_url=HOST, streaming=True,
                          callbacks=[StreamingStdOutCallbackHandler()])

llm_summary  = ChatOllama(model=MODEL_NAME, base_url=HOST, streaming=False)  # silencioso

memory = ConversationSummaryBufferMemory(llm=llm_summary, max_token_limit=4096)

chat = ConversationChain(llm=llm_stream, memory=memory)


print("🤖 Digite 'sair' para encerrar.\n")
while True:
    user = input("Você: ").strip()
    if user.lower() in {"sair", "exit", "quit"}:
        break
    _ = chat.predict(input=user)
    print()