# -*- coding: utf-8 -*-
"""
Created on Sat Mar 29 08:54:32 2025

@author: miles
"""
import tkinter as tk
import random
import matplotlib.pyplot as plt
import time
from winsound import Beep
from scipy.special import softmax as Softmax
from copy import deepcopy as Copy
class MaxIterError(Exception): ...
class Got2048Error(Exception): ...
root = tk.Tk()
frame = tk.Frame(root, width=300, height=300)
frame.pack()
menu = tk.Menu(root)
root.config(menu=menu)
width = 300
height = 300

def Create(name):
    try: open(name, 'x').close()
    except: pass
def Write(name, data):
    file = open(name+'.txt', 'w')
    file.write(data)
    file.close()
def Read(name):
    return open(name+'.txt', 'r').read()
class Button_Methods:
    def Import():
        clear_frame()
        Create_Input(150, 100, lambda var : exec("""print(Read(var))\nbest_bot.Import(Read(var))\nCreate_Label(150, 175, 'Executed Succesfully')"""), 'File directiory here')
        Create_Button(150, 250, 'Menu', Get_Setting)
        tk.mainloop()
    def Train():
        clear_frame()
        Create_Label(150, 100, 'Please Choose a setting')
        Create_Button(150, 150, 'Default 1', lambda:Real_Train(PARAMS['Default 1'][0], PARAMS['Default 1'][1]))
        Create_Button(150, 200, 'Default 2', lambda:Real_Train(PARAMS['Default 2'][0], PARAMS['Default 2'][1]))
        Create_Button(150, 250, 'Default 3', lambda:Real_Train(PARAMS['Default 3'][0], PARAMS['Default 3'][1]))
    def Game():
        clear_frame()
        Create_Label(150, 20, 'Game Results : ')
        results = Game(best_bot)
        T = tk.Text(frame, height=5, width = 52)
        T.insert(tk.END, f"The amount of moves was {results[0]}\nThe score was {results[1]}\nThe best number was {max(board.BoardList())}")
        T.place(relx = 0.7,rely = 0.3, anchor = tk.CENTER)
        Create_Button(150, 250, 'Menu', Get_Setting)
        tk.mainloop()
    def Timing():
        clear_frame()
        Create_Button(150, 150, 'Menu', Get_Setting)
        if len(time_log) == 0:
            Create_Label(150, 50, 'No Times To Display.')
        else:
            Show([f"The max score is {Shorten(round(best_score))}\nThe max number gotten is {best_number}\nThe most moves gotten is {best_moves}\n",
              "Last 20 times for the games : ",
              '\n'.join([f"{num}" for num in time_log[len(time_log)-20:]]),
              f"avg = {round(sum(time_log) / len(time_log), 4)}\nmax = {round(max(time_log), 4)}\nmin = {round(min(time_log), 4)}",
              "\nAll of the max scores : ",
              '\n'.join([Shorten(score) for score in max_scores]),
              f"Avg score gain per best : {Shorten(round(sum([max_scores[index] - max_scores[index - 1] for index in range(1, len(max_scores))]) / len(max_scores)-1))}"], 52)
        tk.mainloop()
    def Save(var):
        Create(var)
        Write(var, my_str)
        Create_Label(150, 175, 'Executed Successfully')
    def Data():
        global my_str
        clear_frame()
        my_str = str(best_bot)
        print(my_str)
        Create_Input(150, 100, Button_Methods.Save, 'Save as:')
        Create_Button(150, 200, 'Home', Get_Setting)
        tk.mainloop()
    def Stop():
        root.destroy()
        frame.quit()
        raise MaxIterError
    def Run():
        def Run(var):
            try:
                exec(var)
            except:
                pass
        clear_frame()
        Create_Input(150, 100, Run, "Run")
def clear_frame():
    for widget in frame.winfo_children():
        widget.destroy()  # deleting widget
def Create_Button(x, y, my_text, operation):
    tk.Button(frame, text = my_text, command = operation).place(relx = 1 / (width / x), rely = 1 / (height / y), anchor = tk.CENTER)
def Create_Label(x, y, text):
    tk.Label(frame, text=text).place(relx = 1 / (width / x), rely = 1 / (height / y), anchor = tk.CENTER)
def Create_TextBox(width, height, text):
    T = tk.Text(frame, height=height, width=width)
    T.insert(tk.END, text)
    T.pack()
def Create_Menu(name, choices:list, commands:list):
    my_menu = tk.Menu(menu)
    menu.add_cascade(label=name, menu=my_menu)
    for index, choice, command in zip(range(len(choices)), choices, commands):
        if index == 2:
            my_menu.add_separator()
        my_menu.add_command(label = choice, command=command)
def Create_Input(x, y, operation, prompt):
    var = tk.StringVar()
    tk.Label(root, text='Enter here:').place(relx = 1 / (width / x), rely = 1 / (height / y), anchor = tk.CENTER)
    tk.Entry(root,textvariable = var).place(relx = 1 / (width / x), rely = 1 / (height / y), anchor = tk.CENTER)
    tk.Button(root, text=prompt, command=lambda:operation(var.get())).place(relx = 1 / (width / x), rely = (1 / (height / (y + 25))), anchor = tk.CENTER)
def Home():
    clear_frame()
    Create_Button(150, 50, 'Train', Button_Methods.Train)
    Create_Button(150, 100, 'Game', Button_Methods.Game)
    Create_Button(150, 150, 'Timing', Button_Methods.Timing)
    Create_Button(150, 200, 'Save as', Button_Methods.Data)
    Create_Button(150, 250, 'Stop', Button_Methods.Stop)
    Create_Button(225, 200, 'Load', Button_Methods.Import)
add = lambda list1, list2: [n1 + n2 for n1, n2 in zip(list1, list2)]
mul = lambda list1, list2: [n1 * n2 for n1, n2 in zip(list1, list2)]
time_log : list[float] = []
max_scores : list = []
def Shorten(integer):
    end= ""
    for index, n in enumerate(list(reversed(str(round(integer))))):
        end += n
        if (index+1) % 3 == 0:
            end += ','
    end = ''.join(reversed(end))
    end = end.strip()
    end = end.rstrip(', ')
    end = end.lstrip(', ')
    real = end.split(",")
    fstring = ""
    suffixes = ["thousand", 'million', 'billion', 'trillion', 'quadrillion', 'quintillion']
    if len(real) >= 2:
        fstring = f"{real[0].rstrip(',')}.{list(real[1])[0]} {suffixes[len(real) - 2]}"
    else:
        fstring = end
    fstring = fstring.strip()
    return fstring
def Expand(integer):
    end= ""
    for index, n in enumerate(list(reversed(str(round(integer))))):
        end += n
        if (index+1) % 3 == 0:
            end += ','
    end = ''.join(reversed(end))
    end = end.strip()
    end = end.rstrip(', ')
    end = end.lstrip(', ')
    return end
def rand(list1:list[int], Range:list[int]) -> list[int]:
    """
    Randomizes a list by adding or subtracting a random number(decimal place to 1) from each element
    in the range given.
    Parameters
    ----------
    list1 : list[int]
        List to randomize.
    Range : list[int]
        Range to randomize. Do not have to include negative numbers.
    Returns
    -------
    list[int]
        Radnomized list.
    """
    list1[random.randint(0, len(list1)-1)] = (round(random.uniform(Range[0], Range[1]), 1) if random.choice([True, False]) == True else -round(random.uniform(Range[0], Range[1]), 1))
    return list1
ReLU = lambda list1 :list(map(lambda a : max(0, a), list1))
def Sort_Indexes(list1:list[int]) -> list[int]:
    """
    Sorts the Indexes. The first element of the output list will be the highest number
    Parameters
    ----------
    list1 : list[int]
        DESCRIPTION.

    Returns
    -------
    list[int]
        List of indexes, descending order.

    """
    lists = []
    for index, n in enumerate([n + index*0.01 for index, n in enumerate(list1)]):
        lists.append({"index" : index, "value" : n})
    O = []
    for n in sorted(lists, key=lambda x : x["value"], reverse=True):
        O.append(n["index"])
    return O
def lengthen(length:int, string:str) -> str:
    """Lengthens a str with 0s at the start until it is the desired length
    3x. len is 2 and num is '5', returns 05"""
    for n in range(length - len(string)): string = '0' + string
    return string

class Network:
    '''A neural network of sizeable amount.'''
    def __init__(self, size:tuple[int]) -> None:
        self.lens, self.total_len = size, len(size)
        self.biases = []
        self.weights = []
        for n in size:
            self.biases.append([0] * n)
        for index, n in enumerate(size[:-1]): # for n in size with the last num removed
            self.weights.append(([[1]*n*size[index + 1]]))
       # print(self.biases, self.weights, sep='\n')
    def Evaluate(self, Inputs:list[int], Allowed_Outputs:list[int]) -> int:
        '''Forward Propogation. Set inputs to a list of length first layer, andAllowed outputs to the indexes of
        the output that are allowed. Will return highest index in the alloweds.'''
        layers = [add(Inputs, self.biases[0])]
        for num in range(1, self.total_len):
            prev_layer = layers[num - 1]
            my_biases = self.biases[num]
            my_weights = self.weights[num - 1]
            my_len = self.lens[num]
            layers.append(ReLU(add(my_biases, list(map(lambda index : sum(mul(prev_layer, my_weights[index])), [0]*my_len)))))
        last = Sort_Indexes(Softmax(layers[len(layers) - 1]) if PARAMS['Do Softmax'] == True else layers[len(layers) - 1])
        a = 0
        if len(Allowed_Outputs) == 0:
            return last[0]
        while True:
            if last[a] in Allowed_Outputs:
                return last[a]
            a += 1
    def Randomize(self) -> None:
        """Randomizes a random bias set and weight set."""
        for _ in range(2):
            weights, biases = random.choice([self.weights[0], self.weights[1], self.weights[2], self.weights[3]]), random.choice([self.biases[0], self.biases[1], self.biases[2], self.biases[3], self.biases[4]])
            if biases == self.biases[0]:
                self.biases[0] = rand(self.biases[0], PARAMS['Bias Range'])
            elif biases == self.biases[1]:
                self.biases[1] = rand(self.biases[1], PARAMS['Bias Range'])
            elif biases == self.biases[2]:
                self.biases[2] = rand(self.biases[2], PARAMS['Bias Range'])
            elif biases == self.biases[3]:
                self.biases[3] = rand(self.biases[3], PARAMS['Bias Range'])
            elif biases == self.biases[4]:
                self.biases[4] = rand(self.biases[4], PARAMS['Bias Range'])
            if weights == self.weights[0]:
                self.weights[0] = [rand(n, PARAMS['Weight Range']) for index, n in enumerate(self.weights[0])]
            elif weights == self.weights[1]:
                self.weights[2] = [rand(n, PARAMS['Weight Range']) for index, n in enumerate(self.weights[1])]
            elif weights == self.weights[2]:
                self.weights[2] = [rand(n, PARAMS['Weight Range']) for index, n in enumerate(self.weights[2])]
            elif weights == self.weights[3]:
                self.weights[3] = [rand(n, PARAMS['Weight Range']) for index, n in enumerate(self.weights[3])]
    def __str__(self): return f"{self.biases} : {self.weights}"
    def Import(self, string):
        self.biases, self.weights = [eval(x) for x in string.split(' : ')]
def Single_Shift_Left(x) -> None:
    """Shifts a list left. Any duplicates adjacent will be comibned."""
    for _ in range(2):
        for num in range(len(x)):
            while True:
                my_block = x[num]
                if num == 0:
                    break
                my_left = x[num - 1]
                if my_left == my_block:
                    x[num - 1] = my_block*2
                    x[num] = 0
                    break
                if my_left not in (0, my_block):
                    break
                if my_left == 0:
                    x[num - 1] = my_block
                    x[num] = 0
                    num -= 1
    return x
def Single_Shift_Right(x) -> None:
    """Shifts a list right. Any duplicates adjacent will be comibned."""
    for n in range(2):
        for num in range(len(x)):
            while True:
                my_block = x[num]
                if num == PARAMS['Board Size']-1:
                    break
                my_right = x[num + 1]
                if my_right == my_block:
                    x[num + 1] = my_block*2
                    x[num] = 0
                    break
                if my_right not in (0, my_block):
                    break
                if my_right == 0:
                    x[num + 1] = my_block
                    x[num] = 0
                    num += 1
    return x
class Board:
    """2048 board"""
    def __init__(self) -> None:
        self.rows = [([0]*PARAMS['Board Size'])]*PARAMS['Board Size']
        self.columns = [([0]*PARAMS['Board Size'])]*PARAMS['Board Size']
    def Show(self) -> None:
        """prints the board, printing new lines to make it more square"""
        max_len = max([len(str(num)) for num in self.BoardList()])
        #print('')
        lst = Copy(self.rows)
        for index, n in enumerate(lst):
            for index2, n2 in enumerate(n):
                lst[index][index2] = str(lengthen(max_len, str(n2))).strip("'")
            print(f' {" - "} '.join(n))
            for _ in range(max(round(max_len/3) - 1, 0)) : print('')
    def Set_Columns(self) -> None:
        """Aligns columns to match rows"""
        for column_num in range(len(self.columns)):
            self.columns[column_num] = [row[column_num] for row in self.rows]
    def Set_Rows(self) -> None:
        """Aligns rows to match columns"""
        for row_num in range(len(self.rows)):
            self.rows[row_num] = [column[row_num] for column in self.columns]
    def BoardLeft(self) -> None:
        """Shifts the board left"""
        self.rows = list(map(Single_Shift_Left, self.rows))
        self.Set_Columns()
    def BoardRight(self) -> None:
        """Shifts the board right"""
        self.rows = list(map(Single_Shift_Right, self.rows))
        self.Set_Columns()
    def BoardUp(self) -> None:
        """Shifts the board uo"""
        self.columns = list(map(Single_Shift_Left, self.columns))
        self.Set_Rows()
    def BoardDown(self) -> None:
        """Shifts the board down"""
        self.columns = list(map(Single_Shift_Right, self.columns))
        self.Set_Rows()
    def Randomize(self) -> None:
        """Randomly sets an empty cell to a 2(90%) or 4(10%)"""
        rows = list(filter(lambda x : bool(0 in self.rows[x]), range(len(self.rows))))
        row = random.choice(rows)
        place = random.choice(list(filter(lambda x : bool(self.rows[row][x] == 0),range(len(self.rows[row])))))
        self.rows[row][place] = random.choice([2,2,2,2,2,2,2,2,2,4])
        self.Set_Columns()
    def BoardList(self) -> list[int]:
        """Returns the entire board as a list"""
        t = []
        for n in self.rows:
            t += n
        return t
    def Score(self):
        """Scores the board. Adds up all the numbers and adds the 2048 score if there is 2048."""
        return sum(list(map(lambda x:round(x**1.5)+PARAMS['2048 Score'] if x == 2048 else round(x**1.5), self.BoardList())))
def FindMoves(board:Board) -> list[int]:
    """Finds the legal moves of a board object. Returns a list of indeces. 0 for left, 1 for right..."""
    lboard = Copy(board)
    rboard = Copy(board)
    uboard = Copy(board)
    dboard = Copy(board)
    moves = []
    lboard.BoardLeft()
    if lboard.BoardList() != board.BoardList():
        moves.append(0)
    rboard.BoardRight()
    if rboard.BoardList() != board.BoardList():
        moves.append(1)
    uboard.BoardUp()
    if uboard.BoardList() != board.BoardList():
        moves.append(2)
    dboard.BoardDown()
    if dboard.BoardList() != board.BoardList():
        moves.append(3)
    return moves
def Game(bot) -> tuple:
    """Plays a game of 2048 with a given Network object.
    Returns a tuple of the amount of moves, and the total score."""
    start_time = time.time()
    global best_number, best_moves, best_score, board
    board = Board()
    score = 0
    moves = 0
    while True:
        moves += 1
        if 0 in board.BoardList():
            board.Randomize()
        allowed_moves = FindMoves(board)
        if len(allowed_moves) == 0:
            end_time = time.time()
            time_log.append(end_time - start_time)
            score += board.Score()*5
            if max(board.BoardList()) > best_number:
                best_number = max(board.BoardList())
            if moves > best_moves:
                best_moves = moves
            return (moves, score)
        result = bot.Evaluate(board.BoardList(), allowed_moves)
        if result == 0:
            board.BoardLeft()
        elif result == 1:
            board.BoardRight()
        elif result == 2:
            board.BoardUp()
        elif result == 3:
            board.BoardDown()
        score += PARAMS['Per Move'] + board.Score() * PARAMS['Total Weight'] + max(board.BoardList())*PARAMS['Max Num Weight']
def Train(max_score, max_iters) -> None:
    """Trains a bot to get a given score."""

    global best_bot, best_score, first, iteration
    plt.plot(max_scores)
    plt.plot([num for num in range(0, len(max_scores))], [best_score] * len(max_scores), linestyle='dashed', color='g')
    plt.xlabel('Index')
    plt.ylabel('Score')
    plt.title('Best Scores')
    plt.legend(["real score", "goal score"], loc="lower right")
    plt.show()
    print(f"<----------------Score {Shorten(max_score)}---------------->", end=" : ")
    iteration = 0
    running = True
    first = True
    while running:
        iteration += 1
        new = Copy(best_bot)
        new.Randomize()
        moves, score = Game(new)
        if score > best_score:
            if first:
                print('')
                first = False
            board.Show()
            best_bot = Copy(new)
            best_score = score
            max_scores.append(best_score)
            plt.plot(max_scores)
            plt.plot([num for num in range(0, len(max_scores))], [best_score] * len(max_scores), linestyle='dashed', color='g')
            plt.xlabel('Index')
            plt.ylabel('Score')
            plt.title('Best Scores')
            plt.legend(["real score", "goal score"], loc="lower right")
            plt.show()
            iteration = max(0, iteration - 10_000)
        if iteration > max_iters:
            raise MaxIterError("Iteration maximum limit exceeded.")
        if 2048 in board.BoardList():
            raise Got2048Error("We did it!")
            return
        if best_score > max_score:
            running = False
        if iteration % 10 == 0:
            if first:
                print('')
                first = False

            print(f"Iteration {Expand(iteration)} - Score {Shorten(best_score)} - Moves {best_moves} - Number {best_number}")
        first = False
    print("Done ! ")
def Get_Setting():
    global frame
    frame.destroy()
    frame = tk.Frame(root, width=300, height=300)
    frame.pack()
    Home()
    tk.mainloop()
def Real_Train(start, end):
    clear_frame()

    distances = PARAMS['Default Jumps']
    for n in range(round(start / distances), round(end / distances)):
        try:
            Train(n*distances, PARAMS['Default Iters'])
        except MaxIterError:
            print("The maximum iteration length has been exceeded. Stopping now.")
            break
        except Got2048Error:
            print("2048 Has been gotten!")
            break
    Beep(1500, 700)
    print("Done!")
    Create_Label(150, 100, f'Done! It took around {iteration} iterations')
    Create_Button(150, 200, 'Menu', Get_Setting)
    tk.mainloop()
def Show(textlines : list[str], width):
    T = tk.Text(frame, height = len(textlines), width = width)
    for n in textlines:
        T.insert(tk.END, n + "\n")
    T.pack()
PARAMS = {
    "Board Size" : 4,
    'Weight Range' : [0.1, 0.7],
    'Bias Range' : [0.1, 1.5],
    'Network Size' : (16, 20, 15, 20, 4),
    'Do Softmax' : False,
    'Max Num Weight' : 1000,
    '2048 Score' : 10_000_000_000_000, # 1 trillion
    'Total Weight' : 10,
    'Per Move' : 20,
    'Default Jumps' : 500_000, # 500 thousand
    'Default Iters' : 200_000, # 50 thousand
    'Default 1' : (100_000, 50_000_000), #10 million - 50 million
    'Default 2' : (100_000_000, 500_000_000), #100 million - 500 million
    'Default 3' : (1_000_000_000, 5_000_000_000), #1 billion - 5 billion
    'Default Overnight' : (100_000, 5_000_000_000)
    }

def Main() -> None:
    Create_Menu('Extra', ['Exit', 'Run', 'Home'], [Button_Methods.Stop, Button_Methods.Run, Get_Setting])
    global best_bot, best_score, best_moves, best_number
    best_bot = Network(PARAMS['Network Size'])
    best_score = 0
    best_moves = 0
    best_number = 0
    while True:
        Get_Setting()
if __name__ == '__main__':
    Main()
    input("Done? Report your problems to Microsoft : ")
    time.sleep(2)
    print("Reported.")
