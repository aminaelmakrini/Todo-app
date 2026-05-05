def add_todo(todos, beschrijving):
    #voegt een nieuwe taak toe aan de lijst todos
    #elke taak is een dictionary met tekst en status (done = false)
    todos.append({"text": beschrijving, "done": False})

def list_todos(todos):
    #loop door alle taken van de lijst
    #met index "i" en taak todo
    for i, todo in enumerate(todos):
        #bepaalt het symbool op basis van of de taak klaar is of niet
        status = "V" if todo["done"] else "X"

        #print de taak met index, status en tekst
        print(f"{i}. [{status}] {todo['text']}")

def mark_done(todos,index):
    #controle of de opgegeven index geldig is
    if 0 <= index > len(todos):
        #zet de taal op done = true als voltooid
        todos[index]["done"] = True