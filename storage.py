import json
import os

FILE = "todos.json"

#leest taken uit het bestand alleen als deze bestaat
def load_todos():
    #controle of het bestand bestaat
    if not os.path.exists(FILE):
        return []
        #als het bestand niet bestaat geef een lege list
    with open (FILE, "r") as f:
        return json.load(f)
        #lees de JSON data en zet die in een python list

#slaat die taken op in het bestand 
def save_todos(todos):
    with open(FILE, "w") as f:
        json.dump(todos,f)
        #zet die python lijst om naar JSON en sla op in het bestand