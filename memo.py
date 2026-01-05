import sqlite3, os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

print(f"Current working directory: {os.getcwd()}")
print(f"Does .env exist here? {os.path.exists('.env')}")

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL", "https://api.openai.com/v1")
DEPLOY = os.getenv("MODEL")


if not API_KEY:
    raise RuntimeError("API_KEY not set")

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

db = sqlite3.connect("chat.db")
db.execute("CREATE TABLE IF NOT EXISTS m(id INTEGER PRIMARY KEY, role TEXT, content TEXT)")
db.commit()

def add(role,txt):
    db.execute("INSERT INTO m(role,content) VALUES(?,?)",(role, txt)); db.commit()

def msgs():
    return[{"role":r,"content":c}for r,c in db.execute("SELECT role,content FROM m ORDER BY id")]

print("Mini chat(OpenAI+SQLite).CTRL+C to exit.")

while True:
    try: q = input("Ты: ").strip()
    except: print("\пПока!"); break 
    
    if not q: continue
    add ("user", q)
    reply = client.chat. completions.create(model=DEPLOY, messages=msgs()).choices[0].message.content
    add ("assistant", reply) 
    print("Бот:", reply,"\n")