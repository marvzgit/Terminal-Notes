import json
import os

DATA_FILE = 'notes.json'



class Notebook:
    def __init__(self):
        self.data_file = DATA_FILE

    def load_notes(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as file:
                return json.load(file)
        else:
            return []

    def retrieve_note(self, note_id):
        notes = self.load_notes()
        for index, note in enumerate(notes):
            if note['id'] == note_id:
                note_lines = []
                # Seperate note content by lines.
                for i, line in enumerate(note['content'].splitlines(), start=1):
                    note_lines.append(line)
                return note['title'], note_lines, index
        self.message("Note not found!")
        return None, None, None

    def save(self, content):
        with open(self.data_file, 'w') as file:
            json.dump(content, file, indent=4)

    def list_notes(self):
        notes = self.load_notes()
        if notes:
            for note in notes:
                print(f"{note['id']:<3}| {note['title']}")
        else:
            print("No notes availble")

    def update(self, index, new_data):
        notes = self.load_notes()
        notes[index]['content'] = '\n'.join(new_data)
        self.save(notes)

    def print_header(self, title):
        print("\033[2J\033[H", end="")
        print(f"\U0001F4CC Title  : {title}") 
        print(f"\U0001F4C4 Content:\n")

    def print_by_lines(self, content, numbered=False):
        for index, line in enumerate(content, start=1):
            if numbered:
                print(f"{index:<3}| {line}")
            else:
                print(line)

    def add(self, title):
        def generate_id(notes):
            if len(notes) == 0:
                # ID for initial note
                return 1
            else:
                ids = []
                for index, note in enumerate(notes):
                    ids.append(note['id'])
                id = max(ids)+1
                return id

        print("\033[2J\033[H", end="")
        print("TERMINAL NOTES\nTo finish and save, type 'SAVE' on new line and press Enter.")
        print(f"\n\U0001F4CC Title: {title}\n\U0001F4C4 Content:\n")

        lines = []
        while True:
            line = input()
            if line.strip() == "SAVE":
                break
            lines.append(line)

        content = '\n'.join(lines)
        
        notes = self.load_notes()
        
        new_note = {
            "id":generate_id(notes),
            "title":title,
            "content":content
        }

        notes.append(new_note)
        self.save(notes)
        get = input(f"\n'{title}' saved successfully!\nPress 'ENTER' to continue.")

    def append(self, index, title, content):
        print(f"\nAppend to note '{title}':")
        get = input("To finish and save, type 'SAVE' on new line and press Enter.\n'CANCEL' to cancel edit. Press 'ENTER' to continue.")

        self.print_header(title)
        self.print_by_lines(content)
        
        while True:
            line = input()
            if line.strip() == 'SAVE':
                entry = '\n'.join(content)
                notes = self.load_notes()
                notes[index]['content'] = entry
                self.save(notes)
                get = input(f"\nChanges in '{title}' is saved!\nPress 'ENTER' to continue.")
                break
            elif line.strip() == 'CANCEL':
                get = input(f"\n'{title}' no changes was made.\nPress 'ENTER' to continue.")
                break

            # Append new line to content
            content.append(line)

    def delete(self, note_id):
        notes = self.load_notes()        
        title, content, index = self.retrieve_note(note_id)
        if not notes:
            return        
        content_entry = '\n'.join(content)

        consent = input(f"\nDelete '{title}'? [Y/N] : ").lower().strip()
        if not consent:
            self.message("Operation canceled!")
            return
        elif consent == "y":  
            data = {
                "title":title,
                "content":content_entry
            }

            bin_file = 'bin.json'

            with open(bin_file, 'w') as file:
                json.dump(data, file, indent=4)

            del notes[index]
            self.save(notes)
            self.message("Note deleted.")

    def delete_line(self, index, content, line_number=None):
        line = line_number-1
        print(f"\nThis line will be deleted :\nLine {line_number} : {content[line]}")
        entry = input("\nDelete this line? [Y/N] : ").lower()

        if entry == 'y':
            del content[line]
            self.update(index, content)            
            self.message("Line 2 deleted.")
        else:
            self.message("Operation cancelled! No changes was made.")

    def edit(self, note_id):
        title, content, index = self.retrieve_note(note_id)        
        if title:
            self.print_header(title)

            self.print_by_lines(content, numbered=True)

            option = input(f"\n> append \u00B7 edit <line number> \u00B7 insert <line_number>\ndelete <line_number>\n \ntn: ")

            if option == 'append':
                self.append(index, title, content)

            else:
                entry = option.split()
                if len(entry) > 1:
                    action = entry[0]
                    line_number = int(entry[1])
            
                    if action == 'delete':
                        self.delete_line(index, content, line_number)

                    elif action == 'edit':
                        self.edit_line(index, title, content, line_number)

                    elif action == 'insert':
                        self.insert_line(index, title, content, line_number)

    def edit_line(self, index, title, content, line_number=None):
        if not line_number:
            line_number = input("Input line number to edit: ")
        line_active = int(line_number)-1
        print(f"\nEditing line number {line_number}")
        print(f"Current entry : {content[line_active]}")
        new_data = input("New entry     : ") 
        content[line_active] = new_data

        self.print_header(title)
        for line in content:
            print(line)

        confirm = input("\nSave changes? [Y/N] : ").strip().lower()
        if confirm == 'y':
            self.update(index, content)
            self.message("Changes saved.")
        else:
            self.message("Operation cancelled! No changes was made.")

    def insert_line(self, index, title, content, line_number):
        if line_number < 1:
            self.message("Line should start at 1.")
            return
        if line_number > len(content):
            self.message("Line out of range!")
            return
        
        print("\033[2J\033[H", end="")
        print("TERMINAL NOTES\nTo finish and save, type 'SAVE' on new line and press Enter.")
        print(f"\n\U0001F4CC Title: {title}\n\U0001F4C4 Content:\n")
        print(f"Inserting new line before line {line_number}.")
        while True:
            line = input()
            if line.strip() == 'SAVE':
                entry = '\n'.join(content)
                notes = self.load_notes()
                notes[index]['content'] = entry
                self.save(notes)
                get = input(f"\nChanges in '{title}' is saved!\nPress 'ENTER' to continue.")
                break
            elif line.strip() == 'CANCEL':
                get = input(f"\n'{title}' no changes was made.\nPress 'ENTER' to continue.")
                break

            # Append new line to content
            content.insert(int(line_number)-1, line)
        
    def view(self, note_id):
        title, content, index = self.retrieve_note(note_id)        
        if title:
            self.print_header(title)

            self.print_by_lines(content, numbered=False)

            option = input(f"\n> append \u00B7 edit \u00B7 delete \n\ntn: ")

            if option == 'append':
                self.append(index, title, content)
            elif option == 'edit':
                self.edit(note_id)
            elif option == 'delete':
                self.delete(note_id)

    def user_input(self):
        user_input = input("tn: ").strip()
        if user_input:
            entry = user_input.split()
            if len(entry) > 1:
                action = entry[0]
                try:
                    note_id = int(entry[1])
                except ValueError:
                    note_id = False            
        
                if action == 'add':
                    title = user_input[4:]
                    self.add(title)

                elif action == 'delete':
                    if note_id:
                        self.delete(note_id)
                    else:
                        self.message("'id' must be a number.")

                elif action == 'edit':                    
                    if note_id:
                        self.edit(note_id)
                    else:
                        self.message("'id' must be a number.")

                elif action == 'view':
                    if note_id:
                        self.view(note_id)
                    else:                    
                        self.message("'id' must be a number.")
            
            elif user_input == 'sort':
                self.sort_notes()

            elif user_input == 'exit':
                exit()

    def display(self):
        while True:
            try:
                print("\033[2J\033[H", end="")
                print(f"\n{" "*19}TERMINAL NOTES\n{'-'*56}")

                self.list_notes()

                print(f"{'-'*56}")
                print("> add <title> \u00B7 list \u00B7 view <id> \u00B7 edit <id> \n delete <id> \u00B7 search <query> \u00B7 config \u00B7 help \u00B7 sort \nexit\n")
                
                self.user_input()                    

            except (KeyboardInterrupt, EOFError):
                exit()

    def message(self, message=None):
       get = input(f"\n{message}\nPress 'ENTER' to continue.")
    
    def sort_notes(self):
        notes = self.load_notes()
        note_titles = []
        sorted_notes = [None] * len(notes)
        
        for note in notes:
            note_titles.append(note['title'])
        
        note_titles.sort(key=str.lower)
        
        for index, note in enumerate(notes, start=1):
            i = note_titles.index(note['title'])
            sorted_notes[i] = note

        self.save(sorted_notes)
        
        self.message("Sorted!")



if __name__ == '__main__':
    notebook = Notebook()
    notebook.display()