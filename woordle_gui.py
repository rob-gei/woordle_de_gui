import tkinter as tk
from tkinter import ttk
import random 

with open("woordle_de_gui/words.txt", encoding="latin-1") as f:
    words = [w.strip().upper() for w in f if len(w.strip()) == 5]

root = tk.Tk()
root.geometry("1080x1920")
root.configure(bg="#424242")

welcome = tk.Label(root,
    bg="#424242",
    fg="white",
    wraplength=500,
    font = ("Arial", 20), 
    height= 5, 
    width= 70, 
    text= "Wilkommen zu meinem Woordle. Versuche das 5 Stellige deutsche Wort zu erraten. Du hast 6 Versuche!")
welcome.grid(row=0, column=0, columnspan=7, padx=5, pady=10)
restart = tk.Label(root,
    bg="#424242",
    fg="white",
    wraplength=600,
    font = ("Arial", 20), 
    text= "Möchtest du nochmal spielen? Drücke j für ja und n für nein!") 
labels = []

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(6, weight=1)

for r in range (1,7):
    for i in range (5):
        lbl= tk.Label(root, bg = "Gray", fg= "white",width= 10, height= 5, text= f"")
        labels.append(lbl)
        lbl.grid(row=r+1, column= i+1, padx=5, pady= 5)


word = random.choice(words).upper()
aktive_label = 0
keys_pressed = []
aktive_row = 1
word_list = list(word.upper())
dopple_letters = []
round_aktive = True

def restart_round():
    global word, aktive_label, keys_pressed, aktive_row, dopple_letters, round_aktive, word_list
    word = random.choice(words).upper()
    aktive_label = 0
    keys_pressed = []
    aktive_row = 1
    word_list = list(word.upper())
    dopple_letters = []
    round_aktive = True
    for lbl in labels:
        lbl.config(text="", bg="Gray", fg="white")
    restart.grid_forget()

def key_pressed (event):
    global aktive_label, aktive_row, keys_pressed, word_list, round_aktive
    
    key = event.char
    key_name = event.keysym
    
    
    if not round_aktive:
        if key_name.lower() == "j":
            welcome.config(text= "Wilkommen zu meinem Woordle. Versuche das 5 Stellige deutsche Wort zu erraten. Du hast 6 Versuche!", fg = "White")
            restart_round()
        elif key_name.lower() == "n":
            root.destroy()
        else: 
            restart.config(text = "Drücke entweder j für ja oder n für nein!")
        return
    if round_aktive == True:
        if key.isalpha() and len(key) == 1:

            if len(keys_pressed) < 5:
                labels[aktive_label].config(text = key_name.upper())
                aktive_label += 1 
                keys_pressed.append(key_name.upper())
            

        elif aktive_label > 0 and len(keys_pressed) >= 1:
            
            if key_name == "BackSpace":
                aktive_label -= 1
                labels[aktive_label].config(text = "")
                keys_pressed.pop(-1)
                
        
        if len(keys_pressed) == 5 and key_name == "Return":
            guessed_word = "".join(keys_pressed)
            if guessed_word not in words:
                welcome.config(text ="Das Wort ist nicht in der Liste. Bitte gebe ein anderes deutsches Wort ein!", fg = "red")
                return
            dopple_letters = []
            row_colors =["Grey"] * 5
            start_index = (aktive_row -1) * 5

            for i in range (5):
                if keys_pressed[i] == word_list[i]:
                    row_colors[i] = "Green"
                    dopple_letters.append(keys_pressed[i])

            for i in range (5):    
                if keys_pressed[i] in word_list:
                    if row_colors[i] != "Green":
                        count_word_list = word_list.count(keys_pressed[i])
                        count_dopple_letters = dopple_letters.count(keys_pressed[i])
                    
                        if count_word_list > count_dopple_letters:
                            row_colors[i] = "Yellow"
                            dopple_letters.append(keys_pressed[i])
                        

            for i in range (5):  
                current_letter = start_index + i
                bg_color = row_colors[i]
                fg_color = "Black" if row_colors[i] == "Yellow" else "White"
                labels[current_letter].config(bg = bg_color, fg = fg_color )
           
            if row_colors == ["Green"] * 5:
                round_aktive = False
                welcome.config(text="Du hast das Wort erraten!", fg= "green")
                restart.grid(row=8, column=0, columnspan=7, padx=5, pady=10)
                root.update_idletasks()
            
            elif aktive_row == 6:
                welcome.config(text =f"Vorbei! Das richtigte Wort war {word.upper()}!", fg = "red")
                restart.grid(row=8, column=0, columnspan=7, padx=5, pady=10)
                root.update_idletasks()
                round_aktive = False 

            aktive_row += 1
            keys_pressed = []
            
            
        

root.bind("<Key>", key_pressed)


root.mainloop()