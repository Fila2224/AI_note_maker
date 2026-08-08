from google import genai
from dotenv import load_dotenv
import os
import sqlite3

load_dotenv()
API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key=API_KEY)
database = sqlite3.connect('database.db')
cursor = database.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS memory(number int PRIMARY KEY,info TEXT,title TEXT)""")
memory = sqlite3.connect('memory.db')
memory_cursor = memory.cursor()
memory_cursor.execute("CREATE TABLE IF NOT EXISTS AI_memory(number int,info TEXT,title TEXT)")
def note_maker():
    tag = input("Enter tag of a note: ")
    text = input("Enter text of a note: ")
    print("all this information is for you")
    cursor.execute("INSERT INTO memory (info,title) VALUES(?,?)",(tag,text,))
    database.commit()
def note_explorer():
    tags = []
    for row in cursor.execute("SELECT * FROM memory"):
        tags.append(row[1])
        #print(row)
    tag = input("Enter a question for your a notes: ")
    tag_response = client.models.generate_content(model = "gemini-3.6-flash",
                                                  contents=f"you have these tags --{tags}-- SELECT ONLY ONE the output will be the tag nothing more nothing less -- please pick the tags matching this input: {tag} ")
    row = cursor.execute("SELECT title FROM memory WHERE info = ?",(tag_response.text,)).fetchall()
    response = client.models.generate_content(model = "gemini-3.6-flash",contents=f"your information about user is --{row}-- the output will be an answer to {tag} the output will be structured like : on the top will be a title that will say what it answers to and under it will be the answer to question")
    memory_cursor.execute("INSERT INTO AI_memory (info,title) VALUES(?,?)",(tag_response.text,response.text,))
    memory.commit()
    return response.text
while True:
    nu = input("Enter a 1=make_note,2=ask on a note AN AI!!!!: ")
    if nu =="1":
        note_maker()
    if nu =="2":
        note_explorer()
    if nu =="3":
        print(cursor.execute("SELECT * FROM memory").fetchall())
    if nu =="4":
        break