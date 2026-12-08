import requests
project_name = "refund desk AI agent"
developer = "deepa"

print(f"Welcome to {project_name}")
print(f"Developer : {developer}")
print(f"AI Engineering Journey Started")

url = "http://localhost:11434/api/generate"


def generate_ai_response(prompt):

    payload = {
        "model" : "qwen2.5-coder:3b",
        "prompt" : prompt,
        "stream" : False
    }
    try:
        response = requests.post(url, json=payload, timeout=60)

        response.raise_for_status()

        result = response.json()

        return result["response"]

    except requests.exceptions.Timeout:
        print("Ollama took too long time to respond")
        print("Please try again")
        return None
    except requests.exceptions.HTTPError as e:
        print("Http Error : ",e)
        return None
    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to Ollama")
        print("Please make sure Ollama running")
        return None

if __name__ == "__main__":
    ai_response = generate_ai_response("Explain what is a refund policy?")
    if ai_response:
        print("AI Response : ", ai_response)