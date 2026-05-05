from storage import load_todos, save_todos

from todo_manager import add_todo, list_todos, mark_done

def main():
    #laad de bestaande taken uit het bestand
    todos = load_todos()

    #toon menu aan gebruiker in een loop
    while True:
        print("\n1. Add todo")
        print("\n2. list todos")
        print("\n3. Mark Done")
        print("\n4. exit")

        keuze = input("Keuze: ")

        if keuze == "1":
            #vraag de beschrijving van de nieuwe taak
            tekst = input("Beschrijving: ")
            add_todo(todos, tekst)
        elif keuze == "2":
            #toon alle taken
            list_todos(todos)
        elif keuze == "3":
            #vraag index van de taak die klaar is
            index = int(input("Index: "))
            mark_done(todos, index)
        elif keuze == "4":
            #sla eerst de taken op voor afsluiten
            save_todos(todos)
            break
        else:
            print("Ongelidige keuze")
    

if __name__ == "__main__":
    main()


