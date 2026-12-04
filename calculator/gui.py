"""The calculator window.

ROLE: Medium - App GUI

Your job: build the calculator's window using tkinter (built into Python,
nothing to install). A starter window is already here so you can run it.

Want a different GUI library? Go for it - just add it to requirements.txt
so everyone else can install it, and keep run() as the entry point
(main.py calls it).

To do:
  - A display that shows what the user has typed so far.
  - Buttons for 0-9, ".", +, -, *, /, = and C (clear).
  - Clicking a number/operator button adds it to the display.
  - "=" calls calculate(display_text) and shows the result.
  - "C" clears the display.
  - If calculate() raises ValueError or ZeroDivisionError, show
    "Error" (or the message) instead of crashing.

Stretch goals:
  - Keyboard support (typing numbers, Enter for =, Escape for clear).
  - Make it look nice!

You don't need the other roles to be finished to work on layout -
until they are, "=" will just show an error.

Run it with: python main.py
"""

import tkinter as tk  # |||| feel free to use whatever library you want |||

from calculator import calculate


class CalculatorApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Calculator")

        # The text shown at the top of the calculator.
        self.display = tk.StringVar(value="")
        tk.Entry(root, textvariable=self.display, font=("Arial", 20), justify="right").grid(
            row=0, column=0, columnspan=4, sticky="ew"
        )

        ## @brief Create and arrange the calculator buttons.
        # @details Maps number, decimal, operator, and clear labels to grid
        # positions. Each button invokes the appropriate display method.
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("+", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("*", 3, 3),
            ("C", 4, 0), ("0", 4, 1), (".", 4, 2), ("/", 4, 3),
        ]
        for label, row, column in buttons:
            command = self.clear if label == "C" else lambda char=label: self.press(char)
            tk.Button(root, text=label, command=command).grid(
                row=row, column=column, sticky="nsew"
            )

        tk.Button(root, text="=", command=self.equals).grid(
            row=5, column=0, columnspan=4, sticky="nsew"
        )

    ## @brief Append a character to the calculator display.
    # @param char Number or operator clicked by the user.
    # @return None
    def press(self, char: str) -> None:
        self.display.set(self.display.get() + char)

    ## @brief Clear the calculator display.
    # @return None
    def clear(self) -> None:
        """Called when C is clicked."""
        self.display.set("")

    def equals(self) -> None:
        """Called when = is clicked."""
        # TODO: call calculate(self.display.get()), show the result,
        # and handle ValueError / ZeroDivisionError.
        raise NotImplementedError


def run() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()
