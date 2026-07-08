import tkinter as tk

# --- LÓGICA DE LA APLICACIÓN ---
click_count = 0

def click_handler():
    global click_count
    click_count += 1
    click_label.config(text=f"Clics: {click_count}")

# --- INTERFAZ GRÁFICA ---
root = tk.Tk()
root.title("Contador de Clics")
root.geometry("300x200")

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(expand=True)

click_label = tk.Label(frame, text=f"Clics: {click_count}", font=("Arial", 20))
click_label.pack(pady=10)

click_button = tk.Button(
    frame, 
    text="Haz clic aquí", 
    command=click_handler,
    font=("Arial", 14),
    bg="lightblue",
    activebackground="deepskyblue"
)
click_button.pack(pady=10)

# --- INICIO ---
if __name__ == "__main__":
    root.mainloop()