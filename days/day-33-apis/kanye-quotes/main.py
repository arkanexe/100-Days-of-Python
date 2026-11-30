# from pydoc import text
from tkinter import Button, Canvas, PhotoImage, Tk

import requests


def get_quote() -> None:
    # Write your code here:
    # 1. Make a GET request to https://api.kanye.rest (with timeout=15)
    # 2. Call response.raise_for_status()
    # 3. Parse the JSON to extract the "quote" text
    # 4. Update quote_text on the canvas with canvas.itemconfig(...)

    response = requests.get(url="https://api.kanye.rest")
    response.raise_for_status()
    data = response.json()["quote"]

    canvas.itemconfig(quote_text, text=data)
    print(data)

window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414)
background_img = PhotoImage(file="background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(
    150,
    207,
    text="Kanye Quote Goes HERE",
    width=250,
    font=("Arial", 20, "bold"),
    fill="white",
)
canvas.grid(row=0, column=0)

kanye_img = PhotoImage(file="kanye.png")
kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote)
kanye_button.grid(row=1, column=0)

window.mainloop()
