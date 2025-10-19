import requests
import json


def query_ollama(prompt, model="llama3"):
    print("Contacting LLM")
    payload = {"model": model, "prompt": prompt}
    with requests.post("http://localhost:11434/api/generate", json=payload, stream=True) as r:
        for line in r.iter_lines():
            if not line:
                continue
            obj = json.loads(line.decode("utf-8"))
            chunk = obj.get("response", "")
            if chunk:
                print(chunk)
                yield chunk  # yield partial text instead of returning full response
