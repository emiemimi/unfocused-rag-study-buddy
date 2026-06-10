import requests
import os
from dotenv import load_dotenv
import time
import random
import threading
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


load_dotenv()
API_KEY = os.getenv('API_KEY')
INTERRUPTION_INTERVAL = 30
MAX_TOKENS = 400
DEBUG_RETRIEVAL = False


def load_file(file):
    with open(file) as f:
        return json.load(f)


def give_random_facts(facts, pending_facts, lock):
    ticks = INTERRUPTION_INTERVAL # initialise the time interval
    level = 0
    counter = 0
    while True:
        time.sleep(ticks)
        if counter >= 3 and level <= 2:
            level +=1
            counter = 0
        choice = random.choice(list(filter(lambda x: x["weirdness_level"] == level, facts)))
        counter += 1
        with lock:
            pending_facts.append({"message": {"role": "assistant", "content": f"Autonomous random fact "
                                                                              f"id: {choice['id']}; "
                                                                              f"chapter_number: {choice['chapter_number']}; "
                                                                              f"chapter_title: {choice['chapter_title']}; "
                                                                              f"topic: {choice['topic']}; "
                                                                              f"weirdness_level: {choice['weirdness_level']}; "
                                                                              f"fact: Did you know? {choice['fact']}; "
                                                                              f"source_note: {choice['source_note']}."},
                                  "print_text": f"Did you know? {choice['fact']}"})


def chatbot(full_log, pending_facts, lock, vectorizer, matrix, texts):
    while True:
        user_input = input("> ") # get the user's message
        if user_input.lower() in ["quit", "exit", "stop", "bye"]: # exit condition for the while loop
            break
        relevant_texts = retrieve(user_input, vectorizer, matrix, texts)
        if DEBUG_RETRIEVAL:
            for text in relevant_texts:
                print(text["id"], text["chapter_title"])
        context_message = [{"role": "user", "content": f"Use the following textbook excerpts if relevant. If they do not answer the question, say so."
                                                        f"\nText0: id {relevant_texts[0]['id']}, "
                                                        f"chapter_title {relevant_texts[0]['chapter_title']}, "
                                                        f"text {relevant_texts[0]['text']}; "
                                                        f"\nText1: id {relevant_texts[1]['id']}, "
                                                        f"chapter_title {relevant_texts[1]['chapter_title']}, "
                                                        f"text {relevant_texts[1]['text']}; "
                                                        f"\nText2: id {relevant_texts[2]['id']}, "
                                                        f"chapter_title {relevant_texts[2]['chapter_title']}, "
                                                        f"text '{relevant_texts[2]['text']}'."}]
        with lock:
            full_log.append({"role": "user", "content": user_input}) # save the user's message to the list
            if len(full_log) <= 10:
                api_messages = full_log[0:1] + context_message + full_log[1:]
            else:
                api_messages = full_log[0:1] + context_message + full_log[-10:]
        response = requests.post( # call the LLM
            'https://api.berget.ai/v1/chat/completions',
            headers={
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {API_KEY}'
            },
            json={
                'model': 'openai/gpt-oss-120b',
                'messages': api_messages,
                'temperature': 0.7,
                'max_tokens': MAX_TOKENS
            }
        )
        result = response.json()
        chatbot_message = result['choices'][0]['message']['content']
        print(chatbot_message)
        with lock:
            full_log.append({"role": "assistant", "content": chatbot_message})
            facts = pending_facts.copy()
            pending_facts.clear()
            for fact in facts:
                full_log.append(fact["message"])
        for fact in facts:
            print(fact["print_text"])


def save_log(full_log, file):
    os.makedirs(os.path.dirname(file), exist_ok=True)
    with open(file, "w") as f:
        json.dump(full_log, f)


def load_log(file):
    with open("prompts/system_prompt.md") as f:
        system_prompt = {"role": "system", "content": f.read()}
    if os.path.exists(file):
        full_log = load_file(file)
        full_log[0] = system_prompt
    else:
        full_log = [system_prompt]
    return full_log


def build_vectorizer(chunks):
    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)
    return vectorizer, matrix


def retrieve(user_question, vectorizer, matrix, texts):
    user_vector = vectorizer.transform([user_question])
    scores = cosine_similarity(matrix, user_vector).flatten()
    best_3 = np.argsort(scores)[-3:][::-1]
    return [texts[i] for i in best_3]


def main():
    full_log = load_log("logs/conversation_log.json")
    facts = load_file("data/jurafsky_facts.json")
    pending_facts = []
    chunks = load_file("data/jurafsky_chunks.json")

    vectorizer, tfidf_matrix = build_vectorizer(chunks)

    lock = threading.Lock()
    thread = threading.Thread(target=give_random_facts, args=(facts, pending_facts, lock), daemon=True)

    thread.start()
    chatbot(full_log, pending_facts, lock, vectorizer, tfidf_matrix, chunks)

    save_log(full_log, "logs/conversation_log.json")


if __name__ == "__main__":
    main()


#TODO: test the heartbeat functions as it should
#TODO: learn about threading and implement it
#TODO: find skills that would be interesting to implement
#TODO: find a list of weird random facts, feed it to the agent
#TODO: make? a list of relevant good-to-know facts, feed it to the agent
#TODO: find out how to feed Jurafsky & Martin to the agent, and do it
