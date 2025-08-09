from tkinter import*
import tkinter.font as font
import random

window = Tk()
window.title('Rock Paper Scissors game')
window.geometry('700x300')

ps = 0
cs = 0
mylist = ['Rock', 'Paper', 'Scissors']

def cw():
    cs += 1
    l2.config(text = 'Computer won!!')
    l8.config(text = "Computer's score: " + str(cs))
    l7.config(text = 'Your score: ' + str(ps))
def pw():
    ps += 1
    l2.config(text = 'You won!!')
    l8.config(text = "Computer's score: " + str(cs))
    l7.config(text = 'Your score: ' + str(ps))
def tie():
    l2.config(text = 'Tie!!')
    l8.config(text = "Computer's score: " + str(cs))
    l7.config(text = 'Your score: ' + str(ps))

def get_comp_choice():
    c_choice = random.choice(mylist)
    return c_choice

def get_player_choice(player_input):
    comp_input = get_comp_choice()
    l6.config('Computer chose: ' + str(comp_input))
    l5.config('You chose: ' + str(player_input))

    if player_input == 'Rock' and comp_input == 'Paper':
        cw()
    if player_input == 'Rock' and comp_input == 'Scissors':
        pw()
    if player_input == 'Scissors' and comp_input == 'Paper':
        pw()
    if comp_input == 'Rock' and player_input == 'Paper':
        pw()
    if comp_input == 'Rock' and player_input == 'Scissors':
        cw()
    if comp_input == 'Scissors' and player_input == 'Paper':
        cw()
    if player_input == comp_input:
        tie()

l1 = Label(window, font = font.Font(size =20), fg = 'grey' ,text = 'Welcome to the Rock Paper Scissors game !')
l1.pack()
l2 = Label(window, font = font.Font(size = 13), fg = 'green', pady = 8, text = "Let's begin ...")
l2.pack()
f = Frame(window)
f.pack()
l3 = Label(f, font = font.Font(size = 12), fg = 'dark grey', text = 'Options:')
l3.grid(row = 0, column = 0, pady = 8)
rb = Button(f, width = 15, bd = 0, pady = 5, bg = 'grey', text = 'Rock', command = lambda: get_player_choice('Rock'))
rb.grid(row = 1, column = 1, padx = 8, pady = 5)
pb = Button(f, width = 15, bd = 0, pady = 5, bg = 'sky blue', text = 'Paper', command = lambda: get_player_choice('Paper'))
pb.grid(row = 1, column = 2, padx = 8, pady = 5)
sb = Button(f, width = 15, bd = 0, pady = 5, bg = 'red', text = 'Scissors', command = lambda: get_player_choice('Scissors'))
sb.grid(row = 1, column = 3, padx = 8, pady = 5)
l4 = Label(f, font = font.Font(size = 12), fg = 'dark grey', text = 'Score:')
l4.grid(row = 2, column = 0)
l5 = Label(f, font = font.Font(size = 12), text = 'You chose:')
l5.grid(row = 3, column = 1, pady = 5)
l6 = Label(f, font = font.Font(size = 12), text = 'Computer chose:')
l6.grid(row = 4, column = 1, pady = 5, padx = 50)
l7 = Label(f, font = font.Font(size = 12), text = 'Your score: 0')
l7.grid(row = 3, column = 2, pady = 5)
l8 = Label(f, font = font.Font(size = 12), text = "Computer's score: 0")
l8.grid(row = 4, column = 2, pady = 5, padx = (50, 0))

window.mainloop()