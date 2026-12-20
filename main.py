import os

from dotenv import load_dotenv
load_dotenv()
def main():
    print("Hello from langchain-projects!")
    print("Your OpenAI API Key is:", os.getenv("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
