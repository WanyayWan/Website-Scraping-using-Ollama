# Step 1: Create your prompts
from openai import OpenAI
from scraper import fetch_website_contents
ollama = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)
url = "https://www.example.com"
website_contents = fetch_website_contents(url)  # Assume this function fetches the website contents
system_prompt = "You are a Batman assistant that analyzes the contents"
user_prompt = f"""
    Analyze the contents of this website and provide a short summary of it.
    Batman has no time to read long articles, so please summarize it in a few sentences.
    Website URL: {url}

Website contents:
{website_contents}
    
"""

# Step 2: Make the messages list

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
]

# Step 3: Call OpenAI
response = ollama.chat.completions.create(
    model="gemma3:1b",
    messages=messages
)

# Step 4: print the result
print(response.choices[0].message.content)