import requests
import os
from dotenv import load_dotenv

load_dotenv() # Nạp cấu hình từ file .env

class AIAssistant:
    def __init__(self):
        self.url = os.getenv("OLLAMA_URL")
        self.model = os.getenv("MODEL_NAME")
        self.knowledge_url = os.getenv("KNOWLEDGE_URL")
        self.knowledge = ""

    def load_data(self):
        try:
            res = requests.get(self.knowledge_url)
            self.knowledge = res.text[:4000]
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False

    def get_response(self, user_input):
        prompt = f"Context: {self.knowledge}\nQuestion: {user_input}\nAnswer in Vietnamese:"
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        
        try:
            response = requests.post(self.url, json=payload)
            return response.json().get('response', "AI Error")
        except:
            return "Connection Error"