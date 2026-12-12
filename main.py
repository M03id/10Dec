import os
from stack import Stack, is_balanced

class CodeEditor:
    def __init__(self):
        self.lines = []
        self.history = Stack()
        self.undo_history = Stack()

    def ADD(self , line, i=None):
        if i is None:
            i = len(self.lines)
        self.lines.insert(i,line)
        self.history.push({"action":"ADD", "line":line, "index": i})
        self.undo_history = Stack()

    def delete(self):
        choose = int(self.line_check(input("line? > ").strip()))
        if choose == 0:
            return
        line = self.lines[choose - 1]
        conform = input(f"{line}\n(y) to conform (n) to cancel > ").strip().lower()
        if conform == 'y':
            self.lines.pop(choose - 1)
            self.history.push({"action":"DELETE", "line":line, "index": choose - 1})
            self.undo_history = Stack()

    def replace(self):
        line = int(self.line_check(input("line? > ").strip()))
        if line == 0:
            return
        index = line - 1
        old_l = self.lines[index]
        new_l = input(f"{old_l}\n(n) to cancel or enter the new line > ")
        if new_l.strip().lower() == 'n':
            return
        self.lines.pop(index)
        self.lines.insert(index, new_l)
        self.history.push({"action":"REPLACE", "old_line":old_l, "new_line": new_l, "index": index})
        self.undo_history = Stack()
        
    def undo(self):
        if self.history.is_empty():
            return
        action = self.history.pop()
        if action["action"] == "ADD":
            self.lines.pop(action["index"])
            self.undo_history.push({"action":"DELETE", "line":action["line"], "index": action["index"]})
        elif action["action"] == "DELETE":
            self.lines.insert(action["index"], action["line"])
            self.undo_history.push({"action":"ADD", "line":action["line"], "index": action["index"]})
        elif action["action"] == "REPLACE":
            new_l = self.lines.pop(action["index"])
            self.lines.insert(action["index"], action["old_line"])
            self.undo_history.push({"action":"REPLACE", "old_line":action["old_line"], "new_line":new_l, "index": action["index"]})

    def redo(self):
        if self.undo_history.is_empty():
            return
        action = self.undo_history.pop()
        if action["action"] == "ADD":
            self.lines.pop(action["index"])
            self.history.push({"action":"DELETE", "line":action["line"], "index": action["index"]})
        elif action["action"] == "DELETE":
            self.lines.insert(action["index"], action["line"])
            self.history.push({"action":"ADD", "line":action["line"], "index": action["index"]})
        elif action["action"] == "REPLACE":
            old_l = self.lines.pop(action["index"])
            self.lines.insert(action["index"], action["new_line"])
            self.history.push({"action":"REPLACE", "old_line":old_l, "new_line":action["new_line"], "index": action["index"]})

    def line_check(self, line):
        while True:
            if not line.isdigit() or 0 > int(line) or int(line) > len(self.lines) or len(self.lines) == 0:
                self.display_editor("Enter a number of line to select, or 0 to cancel")
                line = input("> ").strip()
            else:
                break
        return line

    def display_editor(self, error=None):
        os.system('clear')
        print("                                           Code Editor                                                ")
        print("============ enter (del) ====== enter (undo) or (redo) if already undo ====== enter (exit) ============")
        for i,l in enumerate(self.lines):
            print(i+1 ,"- " ,l )
        print("=======================================================================================================")
        if not is_balanced("".join(self.lines)):
                            print("Warning: Code structure is not balanced!")
        if error:
            print(error)


def main():
    editor = CodeEditor()
    entry= ''
    while True:
        editor.display_editor()
        entry = input("> ")

        if entry.lower().strip() == "exit":
            break

        elif entry.lower().strip() == "undo":
            editor.undo()
            continue

        elif entry.lower().strip() == "redo":
            editor.redo()
            continue
        

        elif entry.lower().strip() == "del":
            editor.delete()
            continue

        elif entry.lower().strip() == "re":
            editor.replace()
            continue

        editor.ADD(entry)


if __name__ == "__main__":
    main()



