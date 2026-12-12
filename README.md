# Code Editor

A simple command-line code editor built with Python. The project
demonstrates how to manage text lines and implement **Undo/Redo**
functionality using a Stack data structure.

## Features

-   **Add lines**: Enter a line of text to append it to the editor.
-   **Delete lines**: Delete a selected line after confirmation.
-   **Replace lines**: Replace the content of a selected line.
-   **Undo**: Reverse the most recent editing operation.
-   **Redo**: Re-apply an operation that was undone.
-   **Line validation**: Check that the selected line number is valid.
    Enter `0` to cancel a line selection.
-   **Bracket balance warning**: Check the editor content for balanced
    brackets and display a warning when the structure is not balanced.

## Project Structure

``` text
.
├── main.py
└── stack.py
```

-   `main.py`: Contains the `CodeEditor` class and the command-line
    interface.
-   `stack.py`: Contains the `Stack` implementation and the
    `is_balanced()` function.

> Make sure the module and function names in your files match the
> imports used in `main.py`.

## Requirements

-   Python 3
-   No third-party packages are required.

## How to Run

1.  Clone the repository:

    ``` bash
    git clone <repository-url>
    ```

2.  Move into the project directory:

    ``` bash
    cd <repository-folder>
    ```

3.  Run the editor:

    ``` bash
    python3 main.py
    ```

## Commands

  Command         Description
  --------------- ---------------------------------
  Type any text   Add it as a new line
  `del`           Delete a selected line
  `re`            Replace a selected line
  `undo`          Undo the last editing operation
  `redo`          Redo the last undone operation
  `exit`          Close the editor

When selecting a line for deletion or replacement, enter its line
number. Enter `0` to cancel.

## How Undo and Redo Work

The editor uses two stacks:

-   `history`: Stores editing operations that have been performed.
-   `undo_history`: Stores the inverse operations needed to redo an
    operation after it has been undone.

When a new editing operation is performed, the redo history is cleared.
This prevents reapplying an outdated operation after the document has
changed.

## Notes

-   The editor currently works in the terminal; it does not provide a
    graphical user interface.
-   The bracket balance check is a basic structural check, not a full
    Python syntax validator.
-   The project is intended as a learning exercise in Python, classes,
    lists, stacks, and operation history.

## Future Improvements

-   Improve input validation and error handling.
-   Add support for inserting a line at a chosen position.
-   Improve bracket and quotation validation.
-   Add file loading and saving.
-   Add a graphical user interface.
