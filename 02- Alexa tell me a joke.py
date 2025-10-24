from tkinter import *
import random

main=Tk()
main.title("Alexa tell me a Joke") 
main.geometry("720x350")
main.config(bg='#eb9ddc')
main.resizable(0,0)

jokes = [] 
try:
    with open('randomJokes.txt', 'r') as file_handler: 
        for line in file_handler: 
            parts= line.strip().split('?', 1)
            if len(parts) == 2:
                jokes.append(tuple(p.strip() for p in parts))
except: 
    pass #ignores file errors

main_joke=None #tracks current joke 
txtarea=Text(main, width=80, height=15, bg="white")

txtarea.place(x=20, y=20, height=250, width=660)
txtarea.insert(END, f"Loaded {len(jokes)} jokes. Click to start. \n\n") 

scrollV=Scrollbar(main, orient='vertical')
scrollV.place(x=670, y=20, height=250, width=30) 

scrollV.config(command=txtarea.yview) # moving the scrollbar scrolls the text
txtarea.config(yscrollcommand=scrollV.set) # the text area moves the scrollbar when scrolled 

def get_joke(): #shows the setup and punchline after 
    global main_joke
    if main_joke:
        txtarea.insert(END, f"Alexa: {main_joke[1]}\n\n") 
        button.config(text="Get Joke") #reset button
        main_joke= None
        return
    if not jokes: return 
    main_joke=random.choice(jokes) 
    txtarea.insert(END, f"Alexa: {main_joke[0]}?\n\n")
    button.config(text="Tell Me!") 
    
button=Button(main, text="Get Joke", command=get_joke, bg='#e072cb', font=("Arial", 14))
button.place(x=20, y=300, height=30, width=150)

main.mainloop()