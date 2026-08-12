import json
import os

DATA_FILE = "notes.json"

def load():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, 'r') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}

def save(notes):
    with open(DATA_FILE, 'w') as file:
        json.dump(notes, file, indent=4)

def add():
    title = input("\nEnter note title: ").strip()
    if not title:
        print("Title cannot be empty!")
        return
    print("\033[2J\033[H", end="")
    print("PYTHON NOTE APP\nTo finish and save, type 'SAVE' on new line and press Enter.")
    print(f"\n\U0001F4CC Title: {title}\n\U0001F4C4 Content:\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "SAVE":
            break
        lines.append(line)

    content = "\n".join(lines)
    
    notes = load()
    notes[title] = content
    save(notes)
    print(f"Note '{title}' added successfully!")

def view():
    notes = load()
    if not notes:
        print("\nNo notes found.")
        print(f"\n\U0001F4C4 ") # emoji page up
        return
    print("\n--- Your Notes ---")
    for title, content in notes.items():
        print(f"\n\U0001F4CC Title: {title}") # emoji push pin
        print(f"\U0001F4C4 Content:\n{content}")
    print("------------------")

def delete():
    title = input("\nEnter the title of the note to delete: ").strip()
    notes = load()
    if title in notes:
        del notes[title]
        save(notes)
        print(f"Note '{title}' deleted successfully!")
    else:
        print("Note not found.")

def edit():
    title = input("\nEnter the title of the note to edit: ").strip()
    notes = load()
    if title in notes:
        note_content = notes[title]
        print(f"\n\U0001F4CC Title: {title}") 
        print(f"\U0001F4C4 Content:\n")

        num = 1
                
        lines = note_content.strip()
        for line in lines:
            print(f"{num}{'|':>3}{line}")
            num += 1

        option = input("Edit options : [1] Append new line [2] Rewrite All [3] Edit by line\n Selection: ")


    else:
        print("Note not found.")

def main():
    print("\033[2J\033[H", end="")    # Clears the screen
    while True:
        print("\n=== PYTHON NOTE APP ===")
        print("1. Add Note\n2. View Note\n3. Edit Note \n4. Delete Note\n5. Exit")
        selection = input("Choose an option (1-5): ").strip()
        if selection == '1':
            add()        
        elif selection == '2':
            view()
        elif selection == '3':
            edit()
        elif selection == '4':
            delete()      
        elif selection == '5':
            break
        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()