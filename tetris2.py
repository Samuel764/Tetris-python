#import modules
from time import sleep as pause
from random import randint as rand
from keyboard import add_hotkey as on_key
import keyboard
#todo list below
"""
todo list

fix bug with long blocks

"""


"""
features

move
rotate
gravity
multiple actions supported within 1 second
lineclears work as intended
pausing enabled
home menu
settings
game runs from menu
"""
#important variables
speed = 1.25
screenHeight = 20
screenWidth = 20
pieceState = [0, 0]
fullrow = []
for x in range(screenWidth):
    fullrow.append(['#', 'block'])
score = 0
gamescreen = ['hi']
emptyrow = gamescreen[0]
def send_data():
    global gamescreen
    global score
    print('gamescreen: ', gamescreen)
    print('score: ', score)
def set_game():
    global fullrow
    global screenHeight
    global screenWidth
    global emptyrow
    global gamescreen
    global score
    gamescreen = []
    for x in range(screenHeight):
        temp = []
        for y in range(screenWidth):
            temp.append([' ', 'air'])
        gamescreen.append(temp)
    emptyrow = gamescreen[0]
    fullrow = []
    for x in range(screenWidth):
        fullrow.append(['#', 'block'])
    score = 0
blockpos = [0, 0]
isPaused = False
blocks = [[[[0, 0], [0, 1], [1, 0], [1, 1]]], [[[0, 0], [1, 0], [2, 0], [-1, 0]], [[0, -1], [0, 0], [0, 1], [0, 2]], [[0, 1], [1, 1], [2, 1], [-1, 1]], [[1, -1], [1, 0], [1, 1], [1, 2]]], [[[-1, 0], [0, 0], [1, 0], [1, 1]], [[0, 1], [0, 0], [0, -1], [1, -1]], [[0, -1], [0, 0], [1, 0], [2, 0]], [[0, 0], [0, 1], [-1, 1], [0, -1]]], [[[0, 0], [-1, 0], [1, 0], [1, -1]], [[0, 0], [-1, -1], [0, -1], [0, 1]], [[0, 0], [-1, 0], [-1, 1], [1, 0]], [[0, 0], [0, -1], [0, 1], [1, 1]]], [[[0, 0], [1, 0], [0, 1], [0, -1]], [[0, 0], [0, -1], [1, 0], [-1, 0]], [[0, 0], [-1, 0], [0, -1], [0, 1]], [[0, 0], [1, 0], [-1, 0], [0, 1]]], [[[0, 0], [-1, 0], [0, 1], [1, 1]], [[0, 0], [-1, 0], [-1, 1], [0, -1]]], [[[0, 0], [-1, 0], [0, -1], [1, -1]], [[0, 0], [-1, 0], [-1, -1], [0, 1]]]]
#             square                                                  line                                                                                                                                          L                                                                                                                                                  reverseL                                                                                                                                       t                                                                                                                             tetris shape 1                                                          tetris shape 2                                        
def pauseOn(none):
    global isPaused
    isPaused = True
def pauseOff(none):
    global isPaused
    isPaused = False
#functions
class screen:
    def setup():
        global gamescreen
        for x in range(len(gamescreen)):
            for y in range(len(gamescreen[x])):
                if gamescreen[x][y][1] == 'air':
                    gamescreen[x][y][0] = ' '
                elif gamescreen[x][y][1] == 'active':
                    gamescreen[x][y][0] = '@'
                elif gamescreen[x][y][1] == 'block':
                    gamescreen[x][y][0] = '#'
        
    def display():
        global gamescreen
        global screenHeight
        global screenWidth
        global score
        #todo add a better display including points
        printer = ''
        for x in range(screenHeight):
            for y in range(screenWidth):
                printer+=gamescreen[x][y][0]
            printer+='|\n|'
        print('\n'*50)
        temp = '`'*screenWidth
        print(f"|{printer}{temp}|\nscore: {score}")
 
class block:
    def instantiate():
        global gamescreen
        global blockpos
        global screenHeight
        global screenWidth
        global pieceState
        temp = rand(0, len(blocks)-1)
        temp2 = rand(0, len(blocks[temp])-1)
        pieceState = [temp, temp2]
        blockpos = [3, int(screenWidth/2)]
        #print(pieceState)
        temp = False
        for x in range(len(blocks[pieceState[0]][pieceState[1]])):
            if gamescreen[blockpos[0] + blocks[pieceState[0]][pieceState[1]][x][0]][blockpos[1] + blocks[pieceState[0]][pieceState[1]][x][1]][1] == 'block':
                temp = True
        #print(gamescreen)
        if temp:
            return 'fail'
        for x in range(len(blocks[pieceState[0]][pieceState[1]])):
            gamescreen[blockpos[0] + blocks[pieceState[0]][pieceState[1]][x][0]][blockpos[1] + blocks[pieceState[0]][pieceState[1]][x][1]][1] = 'active'
        #print(gamescreen)
        return 'success'

    def move(coordinates):
        global gamescreen
        global blockpos
        blockcoords = []
        for x in range(len(gamescreen)):
            for y in range(len(gamescreen[x])):
                if gamescreen[x][y][1] == 'active':
                    blockcoords.append([x, y])
        temp=False
        print(blockcoords)
        try:
            for x in range(len(blockcoords)):
                ypos = blockcoords[x][0]
                xpos  = blockcoords[x][1]
                if gamescreen[ypos+coordinates[0]][xpos+coordinates[1]][1] == 'block':
                    temp=True
        except:
            temp=True
        if temp:
            return 'fail'
        for y in gamescreen:
            for x in y:
                if x[1] == 'active':
                    x[1] = 'air'
        for coords in blockcoords:
            gamescreen[coords[0]+coordinates[0]][coords[1]+coordinates[1]][1] = 'active'
        blockpos[0] +=coordinates[0]
        blockpos[1] +=coordinates[1]
        return 'success'

    def rotate(direction):
        global pieceState
        global gamescreen
        global blocks
        global blockpos
        if direction == 'left':
            mod = -1
        else:
            mod = +1
        pieceState[1]+=mod
        
        try:
            pieceState[1]%=len(blocks[pieceState[0]])
        except:
            pieceState[1]=0
        
        blockcoords=[]
        temp = False
        for x in range(len(blocks[pieceState[0]][pieceState[1]])):
            try:
                if gamescreen[blockpos[0]+blocks[pieceState[0]][pieceState[1]][x][0]][blockpos[1]+blocks[pieceState[0]][pieceState[1]][x][1]][1] == 'block':
                    temp = True
                else:
                    blockcoords.append([blockpos[0]+blocks[pieceState[0]][pieceState[1]][x][0], blockpos[1]+blocks[pieceState[0]][pieceState[1]][x][1]])
            except:
                temp = True
        if temp:
            return 'fail'
        for y in range(len(gamescreen)):
            for x in range(len(gamescreen[y])):
                if gamescreen[y][x][1] == 'active':
                    gamescreen[y][x][1] = 'air'
        for x in range(len(blockcoords)):
            gamescreen[blockcoords[x][0]][blockcoords[x][1]][1] = 'active'
        return 'success'
action_queue = []
def action_log(function, argument):
    global action_queue
    action_queue.append([function, argument])
actions = [['left', ([block.move, (0, -1)])], ['right', ([block.move, (0, 1)])], ['up', ([block.rotate, 'left'])], ['down', ([block.rotate, 'right'])], ['shift', ([pauseOn, None])], ['right shift', ([pauseOff, None])]]

def hotkey_on():
    global actions
    for x in range(len(actions)):
        on_key(actions[x][0], action_log, actions[x][1])
    
def hotkey_off():
    keyboard.unhook_all()


#run code
def play_game(speed=1, screenHeight=20, screenWidth=20):
    #variables
    global isPaused
    global score
    speed *= 1.25
    global gamescreen
    global blockpos
    global pieceState
    global fullrow
    global emptyrow
    global blocks
    global action_queue
    action_queue = []
    set_game()
    #game
    hotkey_on()
    while True:
        block.instantiate()
        screen.setup()
        screen.display()
        temp = False
        for y in gamescreen:
            for x in y:
                if x[1] == 'active':
                    temp=True
        if not temp:
            break
            
        temp = 'success'
        while temp != 'fail':
            #print(temp)
            #print(gamescreen)
            pause(0.70/speed)
            try:
                gamescreen.remove(fullrow)
                gamescreen.insert(0, emptyrow)
                score += 100
            except:
                pass
            for action in action_queue:
                action[0](action[1])
                screen.setup()
                screen.display()
                pause(0.1/len(action_queue))
            action_queue = []
            screen.setup()
            screen.display()
            pause(0.2/speed)
            numActiveSquare = 0
            for y in gamescreen:
                for x in y:
                    if x[1] == 'active':
                        numActiveSquare+=1
            if numActiveSquare > 4:
                print('exit 1')
                keyboard.send('ctrl+f2')
            temp = block.move([1, 0])
            numActiveSquare = 0
            for y in gamescreen:
                for x in y:
                    if x[1] == 'active':
                        numActiveSquare+=1
            if numActiveSquare > 4:
                print('exit 2')
                keyboard.send('ctrl+f2')
            if temp == 'fail':#todo bugs
                for y in range(screenHeight):
                    for x in range(screenWidth):
                        if gamescreen[y][x][1] == 'active':
                            gamescreen[y][x][1] = 'block'
                            score+=1
            screen.setup()
            screen.display()
            while isPaused and keyboard.read_key() != 'right shift':
                pause(0.05)
            #print(f"{gamescreen} \n\n {blockpos}\n\n\n")
    hotkey_off()
    

class menus:
    class home:
        items = {'play': '•', 'settings': ' '}
        def display():
            items = menus.home.items
            printer = '\n'*50+'|'+'`'*20+'|\n|'
            printer+=f'        TETRIS      |\n|'+' '*20+'|\n|'
            printer+=f'   {items["play"]}  Play Game     |\n|'+' '*20+'|\n|'
            printer+=f'    {items["settings"]}  settings     |'
            printer+='\n|                    |'
            printer+='\n|'+'`'*20+'|\n'
            print(printer)
        def change_item():
            items = menus.home.items
            if items['play'] == '•':
                items = {'play': ' ', 'settings': '•'}
            else:
                items = {'play': '•', 'settings': ' '}
            menus.home.items = items
            menus.home.display()
        def hotkey_on():
            on_key('up', lambda:menus.home.change_item())
            on_key('down', lambda:menus.home.change_item())
    class settings:
      speed = 1
      width = 20
      height = 20
      options = {'home': '•', 'width': ' ', 'height': ' ', 'speed': ' '}
      minvals = {'width': 5, 'height': 5, 'speed': 0.5}
      maxvals = {'width': 50, 'height': 50, 'speed': 20}
      def display():
          items = menus.settings.options
          printer = '\n'*50+'|'+'`'*20+'|\n|'
          printer+=f'      Settings      |\n|'+' '*20+'|\n|'
          printer+=f'   {items["home"]}  Main Menu     |\n|'+' '*20+'|\n|'
          printer+=f'    {items["width"]}  width   {menus.settings.width}   |\n|'+' '*20+'|\n|'
          printer+=f'    {items["height"]}  height  {menus.settings.height}   |\n|'+' '*20+'|\n|'
          printer+=f'    {items["speed"]}  speed   {menus.settings.speed}'
          printer+=' '*(5-len(str(menus.settings.speed)))+'|\n|'+' '*20+'|'
          printer+='\n|                    |'
          printer+='\n|'+'`'*20+'|\n'
          print(printer)
      def change_item(direction):
          global menu
          if menus.settings.options['home'] != ' ':
              menu = 'home'
          elif menus.settings.options['speed'] != ' ':
              menus.settings.speed += direction*0.5
              if menus.settings.speed < menus.settings.minvals['speed']:
                  menus.settings.speed = menus.settings.minvals['speed']
              elif menus.settings.speed > menus.settings.maxvals['speed']:
                  menus.settings.speed = menus.settings.maxvals['speed']
          elif menus.settings.options['width'] != ' ':
              menus.settings.width += direction*1
              if menus.settings.width < menus.settings.minvals['width']:
                  menus.settings.width = menus.settings.minvals['width']
              elif menus.settings.width > menus.settings.maxvals['width']:
                  menus.settings.width = menus.settings.maxvals['width']
          elif menus.settings.options['height'] != ' ':
              menus.settings.height += direction*1
              if menus.settings.height < menus.settings.minvals['height']:
                  menus.settings.height = menus.settings.minvals['height']
              elif menus.settings.height > menus.settings.maxvals['height']:
                  menus.settings.height = menus.settings.maxvals['height']
          menus.settings.display()
      def move_focus(direction):
          items = menus.settings.options
          x = -1
          for item in items:
              x+=1
              if items[item] == '•':
                  start = x+direction
          array = []
          for x in range(4):
              if x == start%4:
                  array.append('•')
              else:
                  array.append(' ')
          items = {'home': array[0], 'width': array[1], 'height': array[2], 'speed': array[3]}
          menus.settings.options = items
          menus.settings.display()
      
      def hotkey_on():
          on_key('left', lambda:menus.settings.change_item(-1))
          on_key('right', lambda:menus.settings.change_item(1))
          on_key('up', lambda:menus.settings.move_focus(-1))
          on_key('down', lambda:menus.settings.move_focus(1))
    class game_over:
        items = {'home': '•', 'retry': ' '}
        def display():
            global score
            print('\n'*50)
            printer = '|'+'`'*20+'|\n|     Game Over      |\n|'
            printer+=' '*20+'|\n'
            printer+=f'|      score: {score}'+' '*(7-len(str(score)))+'|\n'
            printer+=f'|    {menus.game_over.items["home"]}   Home        |\n|'
            printer+=' '*20+'|\n'
            printer+=f'|    {menus.game_over.items["retry"]}Try Again      |'
            printer+='\n|'+'`'*20+'|'
            print(printer)
        def change_item():
            items = menus.game_over.items
            if items['home'] == '•':
                items = {'home': ' ', 'retry': '•'}
            else:
                items = {'home': '•', 'retry': ' '}
            menus.game_over.items = items
            menus.game_over.display()
        def hotkey_on():
            on_key('up', menus.game_over.change_item)
            on_key('down', menus.game_over.change_item)

def confirmation():
    global temp
    temp = False
#run code
menu = 'home'
while True:
    if menu == 'home':
        menus.home.hotkey_on()
        menus.home.display()
        on_key('shift', confirmation)
        temp=True
        while temp:
            pause(0.05)
        dictionary = menus.home.items
        if dictionary['play'] != ' ':
            menu = 'tetris'
        else:
            menu = 'settings'
        hotkey_off()
    elif menu == 'tetris':
        play_game(speed=menus.settings.speed, screenWidth=menus.settings.width, screenHeight=menus.settings.height)
        menu = 'game over'
    elif menu == 'game over':
        menus.game_over.display()
        menus.game_over.hotkey_on()
        temp = True
        on_key('shift', confirmation)
        while temp:
            pause(0.05)
        hotkey_off()
        temp = menus.game_over.items
        if temp['home'] == ' ':
            menu = 'tetris'
        else:
            menu = 'home'
            
    elif menu == 'settings':
        menus.settings.display()
        menus.settings.hotkey_on()
        while menu == 'settings':
            pause(0.05)
        hotkey_off()