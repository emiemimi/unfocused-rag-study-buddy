# The Unfocused RAG Study Buddy

The Unfocused RAG Study Buddy is a terminal-based AI agent for studying *Speech and Language Processing* by Daniel Jurafsky and James H. Martin. It answers questions using retrieved textbook context, keeps a local conversation memory, and periodically interrupts with autonomous "Did you know?" facts that become stranger over time.

The goal of the project is to explore how information retrieval can improve an AI agent's context. The agent combines a normal chatbot loop with retrieval-augmented generation, persistent memory, and a heartbeat-style background process.

## Features

- RAG over preprocessed textbook chunks using TF-IDF retrieval.
- Persistent local conversation memory in `logs/conversation_log.json`.
- Autonomous heartbeat facts generated from `data/jurafsky_facts.json`.
- A system prompt stored separately in `prompts/system_prompt.md`.
- Thread-safe shared state between the chatbot and heartbeat using `threading.Lock`.
- OpenAI-compatible chat completion API usage through Berget.AI.

## Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```bash
API_KEY=your_api_key_here
```

## Run

```bash
python main.py
```

Type a study question, such as:

```text
what is perplexity in n-gram language models?
```

To stop the program, type:

```text
exit
```

## Architecture

The main conversation loop reads user input, retrieves relevant textbook chunks, sends the retrieved context and recent conversation history to the model, and stores the answer locally.

The retrieval component uses `TfidfVectorizer` from scikit-learn. The textbook is represented as JSON chunks in `data/jurafsky_chunks.json`. For each user query, the system computes cosine similarity between the query vector and the chunk matrix, then inserts the top retrieved chunks into the API request.

The memory component saves the full conversation to `logs/conversation_log.json`. The API call only sends the system prompt, retrieved context, and the last 10 messages, so the local log can grow without sending the entire history every time.

The heartbeat component runs in a daemon thread. Every interval, it chooses a fact from `data/jurafsky_facts.json`, adds it to a pending queue, and later inserts it into the conversation as an assistant message. This makes the model aware of facts that appeared autonomously.

## Data

The project uses JSON data:

- `data/jurafsky_chunks.json`: textbook chunks used for retrieval.
- `data/jurafsky_facts.json`: merged fact dataset used by the heartbeat.

Those were AI generated from a .txt file manually extracted from the .pdf version of the textbook.

## Limitations And Future Work

The current retrieval system uses TF-IDF, which is simple and explainable but not state of the art. A stronger version could use embeddings, a vector database, hybrid retrieval, reranking, or query routing to avoid retrieving textbook chunks for casual messages.

The current memory system stores conversation history locally, but it does not summarize or index long-term memory. Future work could add memory compaction, and retrieval over old conversations.

A future evaluation should test retrieval quality, answer accuracy, and how often the agent uses irrelevant context. Example tests could compare expected chapters against retrieved chunks for common study questions.

I did not have time to implement this, so a future version could gradually pollute the retrieved textbook context itself. Instead of only adding distracting heartbeat facts, the agent could slowly corrupt or replace study material so that learning becomes harder over time because both the interruptions and the retrieved knowledge become unreliable.

## AI Tool Contribution

AI coding tools were used to help design, debug, and document the project. Contributions included guidance on agent architecture, threading, locks, persistent memory, chapter splitting, fact generation, chunk generation, and documentation. It was not used to directly produce code, and all generated documents were manually reviewed.

