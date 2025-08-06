# 🦜️🔗 Chatbot Local — LangChain + Ollama

Conversação em memória **100 % offline** (ou on-prem), com streaming token-a-token e histórico resumido automaticamente.

```
├── app
│   └── main.py          # ponto de entrada do bot
├── requirements.txt     # dependências Python
└── LICENSE              # licença do projeto
```

---

## ✨ Recursos

| Funcionalidade              | Descrição                                                                                                |
| --------------------------- | -------------------------------------------------------------------------------------------------------- |
| **Streaming em tempo real** | Tokens são impressos conforme o LLM gera (via `StreamingStdOutCallbackHandler`).                         |
| **Memória resumida**        | Usa `ConversationSummaryBufferMemory`; conversa longa → histórico é condensado pelo próprio modelo.      |
| **Configuração via `.env`** | Troque modelo, temperatura, URL do Ollama ou limite de tokens sem tocar no código.                       |
| **Graceful Ctrl-C**         | Interrompe o loop com um “👋 Encerrado.” limpo.                                                          |
| **Portabilidade**           | Basta ter Python 3.9+ e o daemon Ollama com qualquer modelo de chat (ex.: Llama 3, Mistral 7B Instruct). |

---

## 📦 Instalação

```bash
git clone https://github.com/dimmykarson/basic_conversation.git
cd basic_conversation

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### 1 · Instalar o Ollama & baixar um modelo

```bash
curl -fsSL https://ollama.ai/install.sh | sh   # Linux/macOS
ollama pull gpt-oss:20b                        # ou outro modelo
ollama serve &                                 # inicia o daemon na porta 11434
```

> Certifique-se de escolher **um modelo com template de chat**.
> Exemplos compatíveis: `llama3`, `mistral:7b-instruct`, `phi3`, `gemma:2b-it`, `gpt-oss:20b`.

---

## ⚙️ Variáveis de ambiente (opcional)

Crie um arquivo **`.env`** na raiz — qualquer variável ausente cairá no valor-padrão:

| Chave                | Default                  | O que faz                                      |
| -------------------- | ------------------------ | ---------------------------------------------- |
| `OLLAMA_BASE_URL`    | `http://localhost:11434` | Endpoint raiz do daemon Ollama.                |
| `OLLAMA_MODEL`       | `llama3`                 | Nome do modelo/tags (`ollama pull <modelo>`).  |
| `MAX_HISTORY_TOKENS` | `4096`                   | Limite de tokens antes de resumir o histórico. |
| `TEMP`               | `0.7`                    | Temperatura de geração.                        |

Exemplo `.env`:

```
OLLAMA_BASE_URL=http://192.168.0.42:11434
OLLAMA_MODEL=mistral:7b-instruct
MAX_HISTORY_TOKENS=2048
TEMP=0.4
```

---

## 🚀 Executar

```bash
python -m app.main
```

Saída esperada:

```
🤖  Digite 'sair' para encerrar.

Você: Olá!
Bot: Olá! Como posso ajudar hoje?

Você: sair
👋 Encerrado.
```

---

## 🛠️ Personalização rápida

* **Trocar motor** → altere `OLLAMA_MODEL` (ou `MODEL_NAME` no código).
* **Desligar streaming** → mude `streaming=True` para `False` em `llm_stream`.
* **Memory window** → substitua `ConversationSummaryBufferMemory` por `ConversationBufferMemory`, `ConversationTokenBufferMemory`, etc.
* **Integração RAG / agentes** → troque a `ConversationChain` por outras cadeias (p.ex. `ConversationalRetrievalChain`) ou pelo sistema de agentes do LangChain.

---

## 📝 Licença

Distribuído sob os termos da **MIT License** – consulte o arquivo [LICENSE](./LICENSE) para mais detalhes.

---

**Divirta-se hackeando o seu próprio ChatGPT offline!** 😉
