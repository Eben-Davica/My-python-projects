from tkinter import *

def analyze_text():
    text = entry_text.get("1.0", END).strip()  # get full text from Text widget
    word_to_find = entry_word.get().strip()
    
    if not text:
        output_label.config(text="Please enter a sentence!", fg="red")
        return
    
    # Count words
    space_count = text.count(" ")
    total_words = space_count + 1
    
    # Count specific word occurrences
    count = text.lower().split().count(word_to_find.lower()) if word_to_find else 0
    
    # Display results
    output_label.config(
        text=f"Total Words: {total_words}\n'{word_to_find}' appeared {count} time(s)",
        fg="black"
    )
    
    entry_word.delete(0, END)  # clear word entry


root = Tk()
root.title("Word Counter & Finder")

# Sentence input
message_label1 = Label(text='Enter a sentence:', font=('Verdana', 16))
entry_text = Text(font=('Verdana', 14), height=3, width=30)

# Word input
message_label2 = Label(text='Enter word to find:', font=('Verdana', 16))
entry_word = Entry(font=('Verdana', 16), width=15)

# Button and Output
analyze_button = Button(text='Analyze', font=('Verdana', 16), bg='#4CAF50', fg='white', command=analyze_text)
output_label = Label(font=('Verdana', 16, 'bold'), text='')

# Layout
message_label1.grid(row=0, column=0, padx=5, pady=5)
entry_text.grid(row=0, column=1, padx=5, pady=5)
message_label2.grid(row=1, column=0, padx=5, pady=5)
entry_word.grid(row=1, column=1, padx=5, pady=5)
analyze_button.grid(row=2, column=0, columnspan=2, pady=10)
output_label.grid(row=3, column=0, columnspan=2, pady=10)

mainloop()
