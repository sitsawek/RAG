import os
import sys

class Utils:
    def __init__(self):
        pass

    def is_colab(self):
        return 'google.colab' in sys.modules

    def get_pinecone_api_key(self):
        if self.is_colab():
            from google.colab import userdata
            return userdata.get("PINECONE_API_KEY")
        return os.getenv("PINECONE_API_KEY")

    def get_openai_api_key(self):
        if self.is_colab():
            from google.colab import userdata
            return userdata.get("OPENAI_API_KEY")
        return os.getenv("OPENAI_API_KEY")

    def create_dlai_index_name(self, index_name):
        openai_key = self.get_openai_api_key() or "local-user"
        suffix = openai_key[-36:].lower().replace("_", "-")
        return f"{index_name}-{suffix}"
