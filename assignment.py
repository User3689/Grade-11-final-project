#-----------------------------------------------------------------------------
# Name:        assignment.py
# Purpose:     A description of your program goes here. This is a game with many different levels in which the player has the opportunity to encounter various different game mechanisms, such as a grid-based game, scrolling background, platforms, etc.
#
# Author:      Rebecca
# Created:     08-May-2024
# Updated:     4-June-2024
#-----------------------------------------------------------------------------
#I think this project deserves a level 4/4+ because ...
#
#Features Added:
#   -Objects/classes
#   -dragging and dropping (as well as selection) interface
#   -shooting ability
#   -Variety of functions and classes used to increase efficiency and avoid repetition
#   -multiple different screens
#   -Grid based game (using lists within lists)
#   -Increasing difficulty on level 1
#   -multiple levels --> level selection screen
#   -Reading and writing to a file --> variety of features, highscores stay even after the program is closed and restarted
#   -Error checking
#   -User is able to type text to screen
#   -Changing groundlevel (platforms)
#   -Animation --> character and button
#   -Varied types of movement with character: moving left,right and down, jumping, climb ladder, etc
#   -computer controlled separate entities: mobs, boss, obstacles
#-----------------------------------------------------------------------------
import pygame
import random
import time
from datetime import datetime

groundList = (200,480,190, 350,480,410)

class Bullet():
    """
    Spawns the bullets --> movement and display
    
    Attributes
    ----------
    none

    Parameters
    ----------
    x : float
        The x position of the bullet
    y : float
        The y position of the bullet
    direction : string
        Indicates the direction the bullet needs to be shot in

    Methods
    -------
    move
        movement of the x and y position of the bullet
    display
        displays the bullet
    """
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.direction = direction

    def move(self):
        '''    
        movement of the x and y position of the bullet

        Parameters
        ----------
        none

        Returns
        -------
        None
        '''
        if self.direction == "left":
            self.x -= 7
        if self.direction == "right":
            self.x += 7
        if self.direction == "up":
            self.y -= 7

    def display(self,img):
        '''    
        displays the bullet

        Parameters
        ----------
        img : image
            The rendered bullet image to be printed to the screen

        Returns
        -------
        None
        '''
        if self.direction == "up":
            mainSurface.blit(img[0],(self.x,self.y)) #up bullet image
        if self.direction == "right":
            mainSurface.blit(img[1],(self.x,self.y)) #right bullet image
        if self.direction == "left":
            mainSurface.blit(img[2],(self.x,self.y)) #left bullet image

class Ball():
    """
    creates movement and display of balls
    
    Attributes
    ----------
    none

    Parameters
    ----------
    x : float
        The x position of the ball
    y : float
        The y position of the ball
    xSpeed : float
        The x speed of the ball
    ySpeed : float
        The y speed of the ball
    groundLevel : float
        number representing the ground level of the ball, meaning the y position that the ball will be dragged down to by gravity and bounce off of
    range : float
        determines the range that will be used to generate a random number for the speed of the y position
    radius : float
        determines radius of the ball 
    show : boolean
        determines whether the ball will be shown or not

    Methods
    -------
    movement
        movement of the x and y position of the ball
    draw
        displays the ball
    """
    def __init__(self, x, y, xSpeed, ySpeed, groundLevel, range, radius,show):
        self.x = x
        self.y = y
        self.xSpeed = xSpeed
        self.ySpeed = ySpeed
        self.groundLevel = groundLevel
        self.range = range
        self.radius = radius
        self.show = show

    def movement(self):
        '''    
        movement of the x and y position of the ball

        Parameters
        ----------
        none

        Returns
        -------
        None
        '''
        if self.show == True:
            #makes sure the ball will never go off the map
            if self.x > 480: #ball's x position is off the screen
                self.xSpeed *= -1 #switches the direction of the xspeed and consequently the x position of the ball
            if self.x < 0:
                self.xSpeed *= -1
            
            #ball x and y positions:
            self.x += self.xSpeed

            #prevents ball from going through the bottom of the platform
            if self.y+self.ySpeed < 210+self.radius and (self.groundLevel == 410-self.radius or self.groundLevel == 440-self.radius) and self.x > 200: #checks if adding the yspeed to the y position of the ball causes it to be above the bottom of the platform plus its radius (meaning the y position of the bottom of the platform for the ball). Also checks if the ground level is not representative of the top of that platform,because then I wouldn't want the ball to spawn below the platform. Finally, I also check if the x position is greater than 200, because that is the x positon of the platform
                self.y = 210+self.radius #self.y is set to 210+self.radius, meaning it is unable to go above the platform and will be dragged back down to its groundlevel instead
                self.ySpeed = random.randint(10,20) #y speed becomes positive, meaning the ball moves down

            self.y += self.ySpeed
            if self.y >= self.groundLevel:
                self.y = self.groundLevel #sets the ball to the ground level to make sure that it doesn't go through the ground for a few frames
                self.ySpeed = random.randint(self.range,self.range+20)*-1 #y speed becomes negative, meaning it moves up (which creates a bouncing effect)
            elif self.y < 0: #if the y positon of the ball is above the screen
                self.ySpeed = random.randint(10,20) #y speed becomes positive
            else:
                self.ySpeed += 1

            #decide ground level:
            self.groundLevel = 440-self.radius #ground level defaults to the lowest platform (the y position of the platform is 440, meaning the radius of the ball has to be subtracted from it in order to have the ground level for the ball)
            for counter in range (0,6,3): #ground list has three terms per platform, meaning that I need to increase the counter by 3 each time
                if self.x+self.radius > groundList[counter] and self.x < groundList[counter+1]+self.radius and self.y <= groundList[counter+2]-self.radius:#checks if the right side of the ball is greater than the left side of the platform and if the left side of the ball is less than the right side of the platform (I added the radius to the right side so that the platform still goes into effect even if the ball passes 480) in order to check if the ball's x position is within the boundaries of the platform. Then I checked if the y position of the ball is above the y position of the platform minus the radius of the ball
                    self.groundLevel = groundList[counter+2]-self.radius #ground level of the ball is set to the top of the platform minus the radius
                    break #important to make sure the ground level doesnt change prematurely (takes the place of elif)
    
    def draw(self):
        '''    
        displays the ball

        Parameters
        ----------
        none

        Returns
        -------
        None
        '''
        if self.show == True:
            pygame.draw.circle(mainSurface,(255,0,0),(self.x,self.y),self.radius)

class Mob():
    """
    creates movement and display of mobs
    
    Attributes
    ----------
    none

    Parameters
    ----------
    x : float
        The x position of the mob
    y : float
        The y position of the mob
    speedX : float
        The x speed of the mob
    show : boolean
        Boolean representing whether or not the mob should be shown or not

    Methods
    -------
    movement
        moves the x position of the mobs
    display
        displays the mob image and its corresponding health bar
    """
    def __init__(self, x, y, speedX,show):
        self.x = x
        self.y = y
        self.speedX = speedX
        self.show = show
        self.health = 20
        self.end = 35 #represents width of health bar
    
    def movement(self):
        '''    
        moves the x position of the mobs

        Parameters
        ----------
        none

        Returns
        -------
        None
        '''
        self.x += self.speedX
        if self.x+2.5*13 > 350 or self.x < 0: #2.5*13 is the width of the mob image (found using ms paint) times 2.5 (because that is the scale). It is therefore the width of the mob
            self.speedX *= -1 #opposite direction

    def display(self,img):
        '''    
        displays the mob image and its corresponding health bar

        Parameters
        ----------
        img : image
            The rendered mob image to be printed to the screen

        Returns
        -------
        None
        '''
        mainSurface.blit(img,(self.x,self.y),[2.5*23,2.5*641,2.5*13,2.5*15])

        #display mob health bar
        pygame.draw.rect(mainSurface,(255,0,0),(self.x,self.y-5,35,3)) #rectangle for the mob health bar. In order to make the bar follow the mobs, I made the x and y positions depend on that of the mobs.
        for i in range(0,int(self.end)+1,1): #lines are drawn at every pixel and therefore form a solid bar. The width will start at 35, as this is what end is equal to (that is why the width of the above rectangle is also 35)
            pygame.draw.line(mainSurface, (0,255,0), (self.x+i, self.y-5), (self.x+i, self.y-5+3), 1)

class Button():
    """
    Draws button to screen, animates it and creates the mechanism for clicking the button
    
    Attributes
    ----------
    none

    Parameters
    ----------
    x : float
        The x position of the button
    y : float
        The y position of the button
    width : float
        The width of the button
    height : float
        The height of the button

    Methods
    -------
    draw
        Renders and prints text, blits button to the screen
    click
        mechanism for the button to be pressed
    """
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.move = 0
        self.color = (150, 146, 144)
    
    def draw(self,font,textX,textY,text,event):
        '''    
        Renders and prints text, blits button to the screen

        Parameters
        ----------
        font : font
            The rendered font to be used for the text
        textX : float
            The x position of the text
        textY: float
            The y position of the text
        text : string
            The message/text that will be printed to the screen
        event: event type
            The type of event

        Returns
        -------
        None
        '''
        if event == pygame.MOUSEBUTTONDOWN and pygame.mouse.get_pos()[0] >= self.x and pygame.mouse.get_pos()[0] <= self.x + self.width and pygame.mouse.get_pos()[1] >= self.y and pygame.mouse.get_pos()[1] <= self.y + self.height: #if the mouse is down on the button
            self.move = 4
            self.color = (117, 114, 113)
            #move and color is set to the setting they are supposed to be in when the mouse is down on the button
        pygame.draw.rect(mainSurface, self.color, (self.x,self.y+7,self.width,self.height))
        pygame.draw.rect(mainSurface, (0,0,0), (self.x,self.y+self.move,self.width,self.height))
        
        #display text
        buttonText = (font).render(f'{text}',True,(255,255,255))
        buttonTextRect = buttonText.get_rect()
        buttonTextRect.topleft = (self.x+textX,self.y-textY+self.move)
        mainSurface.blit(buttonText, buttonTextRect)

    def click(self,currentState,newState,event,function,downX,downY):
        '''    
        mechanism for the button to be pressed

        Parameters
        ----------
        currentState : string
            The text that represents the game state that the button is currently part of
        newState : string
            The text that represents the new game state that clicking the button will change the game state to
        event: event type
            The type of event
        function : function
            Represents the name of the function that will be called when the button is pressed. It may also be used as a boolean if the button is not meant to call a function/change the gameState
        downX: float
            The x position of the mouse when it was last clicked
        downY: float
            The y position of the mouse when it was last clicked

        Returns
        -------
        string
            what the game state will be set to
        '''
        if event == pygame.MOUSEBUTTONUP:
            self.move = 0
            self.color = (150, 146, 144)
            #reset the move and color to the setting they are supposed to be in when the mouse is not down on the button
            if function != False and (pygame.mouse.get_pos()[0] >= self.x and pygame.mouse.get_pos()[0] <= self.x + self.width and pygame.mouse.get_pos()[1] >= self.y and pygame.mouse.get_pos()[1] <= self.y + self.height) and (downX >= self.x and downX <= self.x + self.width and downY >= self.y and downY <= self.y + self.height): #the mouse x and y positions need to be within the boundaries of the button. Also, the mouse x (downX) and y (downY) positions when the mouse was pressed need to be within the boundaries of the button
                function()
                return newState
        return currentState #the game state doesn't change, so it will just be set to itself

class ErrorText():
    """
    renders and prints text to the screen when there is an error
    
    Attributes
    ----------
    none

    Parameters
    ----------
    text : str
        The message/text to be printed

    Methods
    -------
    draw
        Renders and prints text to the screen
    """
    def  __init__(self,text):
        self.text = text

    def draw(self,font):
        '''
        draws text to the screen
            
        Parameters
        ----------
        font : font
            The rendered font to be used for the text

        Returns
        -------
        None
        '''
        errorText = font.render(f"{self.text}",True,(0,0,0))
        errorTextRect = errorText.get_rect()
        errorTextRect.topleft = (60,150)
        mainSurface.blit(errorText, errorTextRect)


def level1Var():
    '''
    Set up variables for level 1

    initialize all variables in level 1 with different values

    Parameters
    ----------
    none
    
    Returns
    -------
    none
    '''

    global frameCount,obstacleBody,action,direction,gridWidth,gridNum,mainSurface,charPos,tokenPos,score,miniObstacles, futureTime,counter,endCount,delayTime, showObstacles,lives,charImgRect #by default, variables in a function are considered as local (only applying to that function). Therefore, I have to declare that all the variables as global here so that they are considered as global and I can then use them in my main program
    pygame.init()      # Prepare the pygame module for use
    gridWidth = 40
    gridNum = 13 #number of columns and number of rows
    surfaceSize = gridWidth*gridNum   # Desired physical surface size, in pixels.
    mainSurface = pygame.display.set_mode((surfaceSize, surfaceSize))
    frameCount = [0,0,0,0,0,0,0]
    obstacleBodyNum = 8
    obstacleBody = []
    direction = []
    for i in range (obstacleBodyNum):
        obstacleBody.append([i,0])
        direction.append("")
    action = 2 #needs to be right so that the main obstacle doesn't overlap itself
    charPos = [8,8]
    tokenPos = [random.randint(0,12),random.randint(0,12)]
    score = 0
    miniObstacles = [[2,6],[7,9],[8,2]]
    delayTime = 1 #1 second
    futureTime = time.time() + delayTime #increases it by 1 second
    counter = 0 #will be used to count the total amount of seconds this goes on for
    endCount = 20 #represents the total amount of seconds this goes on for
    showObstacles = [False,False,False]
    lives = 3
    charImgRect = [33*2.5,192*2.5,14*2.5,15*2.5] #dimensions of character found with microsoft paint. Each dimension is multipplied by 2.5 (the scale)

def level2Var():
    '''
    Set up variables for level 2

    initialize all variables in level 2 with different values

    Parameters
    ----------
    none
    
    Returns
    -------
    none
    '''
    global mainSurface,moveX,moveY,puzzlePieces,frameCount,mouseDown, snapPos,xMove,yMove,selected,puzzleComplete,previousTime,selectMode
    scale = 0.5
    surfaceSize = 480   # Desired physical surface size, in pixels.
    mainSurface = pygame.display.set_mode((surfaceSize, surfaceSize))
    frameCount = 0

    #allows me to move the whole assembled puzzle
    moveX = 110 
    moveY = 50
    snapPos = ([0+moveX,0+moveY,162*scale,86*scale],[63+moveX,-1+moveY,133*scale,87*scale],[122+moveX,-1+moveY,155*scale,77*scale],[191+moveX,-1+moveY,133*scale,87*scale],[-1+moveX,29+moveY,132*scale,100*scale],[58+moveX,35+moveY,155*scale,77*scale],[128+moveX,29+moveY,133*scale,98*scale],[186+moveX,35+moveY,144*scale,76*scale],[-1+moveX,71+moveY,144*scale,76*scale],[63+moveX,65+moveY,134*scale,100*scale],[122+moveX,70+moveY,158*scale,78*scale],[192+moveX,66+moveY,132*scale,99*scale],[-1+moveX,101+moveY,132*scale,88*scale],[56+moveX,107+moveY,157*scale,76*scale],[128+moveX,101+moveY,133*scale,89*scale],[186+moveX,107+moveY,144*scale,77*scale]) #represents the location of all the puzzle pieces when they are placed int he correct position

    #List that represents the current position of all of the puzzle pieces (randomly generated), along with the coordinates for the location it represents in the puzzle image
    puzzlePieces = [[random.randint(0,400),random.randint(210,400),19*scale,17*scale,162*scale,86*scale],[random.randint(0,400),random.randint(210,400),179*scale,12*scale,133*scale,87*scale],[random.randint(0,400),random.randint(210,400),316*scale,18*scale,155*scale,77*scale],[random.randint(0,400),random.randint(210,400),495*scale,14*scale,133*scale,87*scale],[random.randint(0,400),random.randint(210,400),16*scale,99*scale,132*scale,100*scale],[random.randint(0,400),random.randint(210,400),161*scale,108*scale,155*scale,77*scale],[random.randint(0,400),random.randint(210,400),322*scale,95*scale,133*scale,98*scale],[random.randint(0,400),random.randint(210,400),483*scale,108*scale,144*scale,76*scale],[random.randint(0,400),random.randint(210,400),16*scale,208*scale,144*scale,76*scale],[random.randint(0,400),random.randint(210,400),169*scale,189*scale,134*scale,100*scale],[random.randint(0,400),random.randint(210,400),318*scale,197*scale,158*scale,78*scale],[random.randint(0,400),random.randint(210,400),495*scale,190*scale,132*scale,99*scale],[random.randint(0,400),random.randint(210,400),17*scale,290*scale,132*scale,88*scale],[random.randint(0,400),random.randint(210,400),153*scale,301*scale,157*scale,76*scale],[random.randint(0,400),random.randint(210,400),330*scale,288*scale,133*scale,89*scale],[random.randint(0,400),random.randint(210,400),483*scale,300*scale,144*scale,77*scale]]

    xMove = [] #represents the x movement of the puzzle piece when it is being dragged
    yMove = [] #represents the y movement of the puzzle piece when it is being dragged
    mouseDown = [] #keeps track of whether each puzzle piece has the mouse pressed down on them
    selected = [] #indicates whether each puzzle piece is selected by the player
    puzzleComplete = [] #indicates whether or not the puzzle piece is in its proper place
    for i in range (len(puzzlePieces)):
        xMove.append(False)
        yMove.append(True)
        selected.append(False)
        mouseDown.append(False)
        puzzleComplete.append(False)
    previousTime = time.time() #records the time when the player started the level
    selectMode = False

def level3Var():
    '''
    Set up variables for level 3

    initialize all variables in level 3 with different values

    Parameters
    ----------
    none
    
    Returns
    -------
    none
    '''
    global mainSurface,charPos,groundLevel,bossHealth,keyDown,charSpeed,ballList,bossPos,bossPositions,frameCount,lives,bulletNum,bullets,bulletShow,bulletDirection,mob,charFrameCount,charImgRect,charDirection,patchNumber,totalPatchNum,charIndex,imgGap,end
    mainSurface = pygame.display.set_mode((480, 480))
    charPos = [200,440-15*2.5]
    groundLevel = 440-15*2.5
    bossHealth = 100
    keyDown = [False,False,False,False]
    charSpeed = [4,4]
    ballList = (Ball(30, 40, 5, 4, 440-10, 15, 12,True),Ball(300, 300, 3, 2, 440-10,20, 10,True),Ball(470, 300, 2, 1, 440-10,15,10,True))
    bossPos = [0,300]
    bossPositions = ((0,300),(260,50),(420,50),(420,270)) #possible boss positions
    frameCount = [0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    lives = 10
    bulletNum = 0 #indicates the index that the bullet is on
    bullets = []
    bulletShow = []
    for i in range(0, 20, 1):
        bulletShow.append(False)
        bullets.append(0) #only 20 bullets will theoretically be able to appear on the screen at the same time
    bulletDirection = "up"
    mob = (Mob(60,440-(15*2.5),1,False),Mob(60,440-(15*2.5),1,False),Mob(60,440-(15*2.5),1,False),Mob(60,440-(15*2.5),1,False))
    charFrameCount = [0,0]
    charImgRect = [[34*2.5,32*2.5,12*2.5,15*2.5],[33*2.5,32*2.5,14*2.5,15*2.5]] #dimensions of character found with microsoft paint
    charDirection = "right"
    patchNumber = [1,1]
    totalPatchNum = 8
    charIndex = 0 #the index that represents which character animation (moving or idle) is occuring
    imgGap = 68
    end = 200

def startVar():
    '''
    Set up variables for the start screen

    initialize all variables in the start screen with different values

    Parameters
    ----------
    none
    
    Returns
    -------
    none
    '''
    global surfaceSize, mainSurface
    surfaceSize = 480   # Desired physical surface size, in pixels.
    mainSurface = pygame.display.set_mode((surfaceSize, surfaceSize))

def introScreenVar():
    '''
    Set up variables for the intro screen

    initialize all variables in the intro screen with different values

    Parameters
    ----------
    none
    
    Returns
    -------
    none
    '''
    global mainSurface, write,userText,questionList,currentIndex,attributeList,currentLine,error,colors,errorMessage
    mainSurface = pygame.display.set_mode((480, 480))
    write = False
    userText = ""
    questionList = ("What is your name?","How many siblings do you have?","what is your favorite food?","How are you doing?","What is your favourite primary/secondary color?", "What is your biggest fear?","If you could live anywhere, where would it be?")
    attributeList = ("Name:","Siblings:","Favorite food:","Current feeling:","Favorite color:","Biggest fear:","Dream place to live:") #list based on the questions asked that I can use to record user data
    colors = ("red","orange","yellow","green","blue","purple") #all the possible answers
    currentIndex = 0 #index of the questionList
    currentLine = 0
    error = False
    errorMessage = ()

def levelSelectionVar():
    '''
    Set up variables for the intro screen

    initialize all variables in the intro screen with different values

    Parameters
    ----------
    none
    
    Returns
    -------
    none
    '''
    global mainSurface
    mainSurface = pygame.display.set_mode((600, 480))

def charAnimation(total,index,gap,rect):
    '''
    Creates character animation
    
    cycles through different patches that will later be used to select a specific portion of a sprite sheet in order to create the illusion of movement

    Parameters
    ----------
    total : float
        The total amount of patches in the sprite sheet
    index : float
        Indicates which index of the lists will be changed --> index of 0 refers to the idle animation and index of 1 refers to the moving animation
    gap : float
        The value of the gap between the patches depending on which spritesheet it is supposed to be used for 
    rect : list
        The dimensions of the first patch in the spritesheet (used in order to reset the animation when necessary)
        
    Returns
    -------
    none
    '''
    totalPatchNum = total #total patches changes depending on whether it is for the idle or moving 

    if charFrameCount[index] % 10 == 0: #I made it so that there are specific indexes that correspond with each type of animation (moving and idle) so that they dont interfere with eachother
        if patchNumber[index] == totalPatchNum:
            charImgRect[index] = rect #the portion of the spritesheet that is printed to the screen is set to the dimensions of the first patch

            charFrameCount[index] = 0
            patchNumber[index] = 1
        else:
            charImgRect[index][0] += charImgRect[index][2] + gap*2.5 #also need to add the image gap in addition to the width (times 2.5 because of the scale) to account for the space between the characters in the image
            patchNumber[index] += 1 #passes on to the next patch

    charFrameCount[index] += 1

def editFile(levelNum,score,name,run):
    '''
    writes information to the game receipt file
    
    records if the level was completed, the number of attempts and scores/highscore if applicable

    Parameters
    ----------
    levelNum : float
        Indicates the integer number representing which level the player is on
    score : float
        The value of the score that the user has 
    name : string
        Indicates the user's name
    run : boolean
        Indicates whether or not the level should be recorded as completed (if it is level 3 and the player lost, then it shouldn't be changed to complete because the user has not won)  
        
    Returns
    -------
    none
    '''
    highscore = "" #needs to be set to an empty string originally so that I can add strings to it
    file = open("JOURNEY- Game Receipt",'r')
    fileContents = file.readlines()
    file.close()
    for i in range(len(fileContents)): #cycle through each line of the file
        if fileContents[i] == f'level {levelNum}: incomplete \n' and run == True:
            fileContents[i] = f'level {levelNum}: complete \n'
        if fileContents[i-1][0:8] == f'level {levelNum}:': #checks if it is one line after level 2: complete \n or level 2: incomplete \n, meaning it is the line that has the number of attempts
            attempts = int(fileContents[i].replace("Number of attempts: ","")) + 1 #takes the integer value (by removing the text) and increases it by 1
            fileContents[i] = f'Number of attempts: {attempts} \n' #changes the line of the file to include this new number
        if levelNum != 3: #level 3 doesn't have a highscore and so I dont want this code to run if it is 3
            if fileContents[i-2] == f'level {levelNum}: complete \n': #if it is 2 after the level complete part of the file (the personal highscore)
                if fileContents[i].replace("Personal highscore: ","") != "N/A \n":
                    if score < int(fileContents[i].replace("Personal highscore: ","")) and levelNum == 2:
                        fileContents[i] = f'Personal highscore: {score} \n'
                    elif score > int(fileContents[i].replace("Personal highscore: ","")) and levelNum == 1:
                        fileContents[i] = f'Personal highscore: {score} \n'
                else: #then it is the first time the user has played this level, meaning it should be replaced
                    fileContents[i] = f'Personal highscore: {score} \n'
            if fileContents[i-3] == f'level {levelNum}: complete \n':
                for j in range(len(fileContents[i])): #j will alow me to loop through the indexes of the string
                    if fileContents[i][j].isdigit() == True: #if it is a number then I should add it to the global high score variable
                        highscore = f'{highscore}{fileContents[i][j]}' #add the strings together to get all the number values in one variable
                if highscore.isdigit() == True:
                    if score < int(highscore) and levelNum == 2:
                        fileContents[i] = f'Overall highscore: {score} By: {name} \n'
                    elif score > int(highscore) and levelNum == 1:
                        fileContents[i] = f'Overall highscore: {score} By: {name} \n'
                elif highscore.isdigit() == False: #then it is the first time any user has played this level, meaning it should be replaced
                    fileContents[i] = f'Overall highscore: {score} By: {name} \n'
    
    fileWrite(fileContents)

def textDisplay(font,text,color,x,y):
    '''
    Displays text to the screen

    Parameters
    ----------
    font : font
        Indicates the font to be used for the text
    text : string
        The text that will be rendered
    color : tuple
        The RGB values to indicate the color of the text
    x : float
        Indicates the x position of the text
    y : float
        Indicates the y position of the text  
        
    Returns
    -------
    none
    '''
    text = font.render(f'{text}', True, color)
    textRect = text.get_rect()
    textRect.topleft = (x,y)
    mainSurface.blit(text, textRect)

def fileWrite(fileContents):
    '''
    prints text to the file

    Parameters
    ----------
    fileContents : list
        list that include new/editeds information to be printed to the file document

    Returns
    -------
    none
    '''
    file = open("JOURNEY- Game Receipt",'w')
    for i in range(len(fileContents)):
        file.write(fileContents[i]) #rewrite everything again to the document
    file.close()

def gridBoundaries(gridList,position):
    '''
    Prevents player and obstacles from moving beyond the boundaries of the grid from level 1

    Parameters
    ----------
    gridList : list
        list that represents the all rows and columns in the grid on level 1
    position : list
        list that contains the row and column of the player/obstacle

    Returns
    -------
    list
        the value of the original "position" list, which may have been changed by the if statements in the function
    '''
    if position[0] < 0: #if character goes off the screen
        position[0] = len(gridList)-1 #character spawns on the other side of the screen
    if position[0] > len(gridList)-1:
        position[0] = 0
    if position[1] > len(gridList[0])-1: #could have used any index of gridList
        position[1] = 0
    if position[1] < 0:
        position[1] = len(gridList[0])-1
    return position

def main():
    #-----------------------------Setup------------------------------------------------------#
    """ Set up the game and run the main game loop """
    pygame.init()      # Prepare the pygame module for use
    
    clock = pygame.time.Clock()  #Force frame rate to be slower

    #-----------------------------Program Variable Initialization----------------------------#
    #variables
    globalHighscores = [0,0]
    fmrGameState = ""
    buttons = (Button(150,140,170,30),Button(150,190,170,30),Button(160,200,150,35),Button(430,430,150,35),Button(320,430,150,35),Button(140,250,200,30),Button(140,300,200,30),Button(140,350,200,30),Button(140,200,200,30))
    possibleNum = (-1,1)

    #I could give these two any value because they will only ever be used when the mouse button will be up. For the mouse button to be up, it first has to be down, in which case the variables are changed to the x and y position of the mouse when it was clicked.
    downX = True
    downY = True

    #Load an image
    scale = (2.5,0.5,0.1)
    charImg = [pygame.image.load("images/idle.png"),pygame.image.load("images/walk.png")]
    for i in range(len(charImg)):
        charImg[i] = pygame.transform.scale(charImg[i], (scale[0]*charImg[i].get_width(),scale[0]*charImg[i].get_height()))
    bossImgRight = pygame.image.load("images/bossImg-removebg-preview.png")
    bossImgLeft = pygame.image.load("images/bossImgFlip-removebg-preview.png")
    bulletImg = [pygame.image.load("images/bullet-removebg-preview (1).png"),pygame.image.load("images/bullet-removebg-preview right (1).png"),pygame.image.load("images/bullet-removebg-preview left (1).png")]
    mobImg = pygame.image.load("images/EyeBall Monster-Sheet.png")
    mobImg = pygame.transform.scale(mobImg,(scale[0]*mobImg.get_width(),scale[0]*mobImg.get_height()))
    tokenImg = pygame.image.load("images/token-removebg-preview.png")
    puzzle1 = pygame.image.load("images/puzzle1-removebg-preview.png")
    puzzle1 = pygame.transform.scale(puzzle1,(scale[1]*puzzle1.get_width(),scale[1]*puzzle1.get_height()))
    level2BgImg = pygame.image.load("images/level2Background.png")
    caveImg = pygame.image.load("images/caveBackground.png")
    webImg = pygame.image.load("images/jessica-andrade-big-spiderweb-2-export-removebg-preview.png")
    webImg = pygame.transform.scale(webImg,(scale[2]*webImg.get_width(),scale[2]*webImg.get_height()))
    levelImg = [pygame.image.load("images/level1.png"),pygame.image.load("images/level2.png"),pygame.image.load("images/level3.png"),pygame.image.load("images/level4.png")]
    starImg = pygame.image.load("images/star-removebg-preview.png")
    instructionsImg = pygame.image.load("images/instructionsPage.png")

    #load fonts
    fonts = [pygame.font.Font('Fonts/In the deep dark woods.ttf', 100),pygame.font.Font('Fonts\RestlessSoulBB-Regular.otf',30),pygame.font.Font('Fonts/Lato-Regular.ttf',15),pygame.font.Font('freesansbold.ttf',10),pygame.font.Font('Fonts\RestlessSoulBB-Regular.otf',20)]
    
    #set up variables --> need to call all these functions and declare their corresponding variables as global at the beginning so that it is understood that whenever I call these functions in the main loop, I want the variables to be considered as global (and therefore effect the variables in the main loop)
    #start screen
    startVar()
    global mainSurface
    #intro screen
    introScreenVar()
    global mainSurface, write,userText,questionList,currentIndex,attributeList,currentLine,error,colors,errorMessage
    #level selection
    levelSelectionVar()
    global mainSurface
    #levels
    level1Var()
    global frameCount,obstacleBody,action,direction,gridWidth,gridNum,charPos,tokenPos,score,miniObstacles,futureTime,counter,endCount,delayTime,showObstacles,lives,charImgRect
    level2Var()
    global mainSurface,moveX,moveY,puzzlePieces,frameCount,mouseDown,snapPos,xMove,yMove,selected,puzzleComplete,previousTime,selectMode
    level3Var()
    global mainSurface,charPos,groundLevel,bossHealth,keyDown,charSpeed,ballList,bossPos,bossPositions,frameCount,lives,bulletNum,bullets,bulletShow,bulletDirection,mob,charFrameCount,charImgRect,charDirection,patchNumber,totalPatchNum,charIndex,end
    
    gameState = "start"

    file = open("JOURNEY- Game Receipt",'r')
    fileContents = file.readlines()
    for i in range(len(fileContents)):
        if fileContents[i-3][0:8] == f'level 1:':
            if fileContents[i][0:18] != "Overall highscore:": #if there was an error
                fileContents[i] = "Overall highscore: 0 By: Rebecca \n"
            globalHighscores[0] = fileContents[i] #global highscore now contains the highscore for level 1 in index 0
        elif fileContents[i-3][0:8] == f'level 2:':
            if fileContents[i][0:18] != "Overall highscore:":
                fileContents[i] = "Overall highscore: 200 By: Rebecca \n"
            globalHighscores[1] = fileContents[i]
    file.close()

    #reset game receipt each time the program is re run
    file = open("JOURNEY- Game Receipt",'w')
    file.write("Welcome to JOURNEY- Game Receipt \n")
    file.write(f"Date: {datetime.now()} \n")
    file.write("intro questions: incomplete \n")
    file.write("\n")
    for i in range(1,4,1):
        file.write(f"level {i}: incomplete \n")
        file.write("Number of attempts: 0 \n")
        if i == 1 or i == 2: #only level 1 and 2 have high scores
            file.write("Personal highscore: N/A \n")
            file.write(f"{globalHighscores[i-1]}") #this ensures that the highscores remain even after the program is closed
            file.write("\n")
    file.close()

    #-----------------------------Main Program Loop---------------------------------------------#
    while True:
        ev = pygame.event.poll()    # Look for any event
        if ev.type == pygame.QUIT:  # Window close button clicked?
            break                   #   ... leave game loop
        elif ev.type == pygame.MOUSEBUTTONDOWN: #records the x and y position of the mouse when it was most recently pressed
            downX = pygame.mouse.get_pos()[0]
            downY = pygame.mouse.get_pos()[1]
        if gameState == "start":
            #-----------------------------Event Handling-----------------------------------------#
            gameState = buttons[0].click(gameState,"intro screen",ev.type,introScreenVar,downX,downY) #game state is set to the function so that it is actually changed by the function
            gameState = buttons[1].click(gameState,"instructions",ev.type,startVar,downX,downY)
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...
            if gameState == "intro screen": #if buttons[0] sets the game state to "intro screen" --> if the file indicates the into questions have already been completed, then there is no need to redo the questions and so it shouldn't go back to the intro game state
                file = open("JOURNEY- Game Receipt",'r')
                fileContents = file.readlines()
                for i in range(len(fileContents)):
                    if fileContents[i] == 'intro questions: complete \n': #if the intro questions have already been completed then the game state will go to level selection
                        gameState = "level selection"
                        levelSelectionVar()
                file.close()
            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255,255, 255))

            #print text to screen
            textDisplay(fonts[0],'...JOURNEY...',(0,0,0),100,20)
            buttons[0].draw(fonts[1],3,6,"Start?",ev.type)
            buttons[1].draw(fonts[1],3,6,"Instructions",ev.type)
        elif gameState == "instructions":
            #-----------------------------Event Handling-----------------------------------------#
            gameState = buttons[4].click(gameState,"start",ev.type,startVar,downX,downY)
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255,255, 255))
            mainSurface.blit(instructionsImg, (0,0))
            buttons[4].draw(fonts[1],3,3,"Back to menu",ev.type)
        elif gameState == "intro screen":
            #-----------------------------Event Handling-----------------------------------------#
            buttons[2].click(False,False,ev.type,False,downX,downY)
            if ev.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pos()[0] >= 50 and pygame.mouse.get_pos()[0] <= 50+380 and pygame.mouse.get_pos()[1] >= 100 and pygame.mouse.get_pos()[1] <= 100+40: #checks if the player clicked on the textbox during the question minigame
                    write = True #then, from then on, the write variable is set to true
                else:
                    write = False #if they then press somewhere else, it will be unselected and the write variable will be set to False
            elif ev.type == pygame.MOUSEBUTTONUP:
                if currentIndex > 0 and pygame.mouse.get_pos()[0] >= buttons[2].x and pygame.mouse.get_pos()[0] <= buttons[2].x+buttons[2].width and pygame.mouse.get_pos()[1] >= buttons[2].y and pygame.mouse.get_pos()[1] <= buttons[2].y+buttons[2].height: #If the currentIndex of the question list is equal to 0 I dont want this to run because I want it to be mandatory for the user to input their name. The rest checks if the mouse has been pressed on the button
                    file = open("JOURNEY- Game Receipt",'r')
                    fileContents = file.readlines()
                    file.close()
                    userText = "" #reset
                    currentIndex += 1 #passes on to the next question
                    if currentIndex >= 7: #if the index equals 7, then the button should instead record the intro questions as being complete and change the gameState to the level selection
                        for i in range(len(fileContents)):
                            if fileContents[i] == 'intro questions: incomplete \n':
                                fileContents[i] = 'intro questions: complete \n'

                        fileWrite(fileContents)

                        gameState = "level selection"
                        levelSelectionVar()
            elif ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_RETURN and write == True:
                    error = False #will default to false unless it is changed by the error checking
                    try:
                        if (userText.replace(" ","")).isalnum() == False and currentIndex > 0: #I need to replace all the spaces with nothing (essentially removing them) so that the user is able to input spaces in their writing without any error coming up
                            errorMessage = ErrorText("Please only enter letters/numbers")
                            raise TypeError
                        if currentIndex == 1 and userText.isdigit() == False: #You can only answer the questions about how many siblings you have with a number
                            errorMessage = ErrorText("Please only enter numbers")
                            raise TypeError #recognize this error
                        if currentIndex != 1 and userText.isdigit() == True: #in any other case, you can't use numbers in your answer
                            errorMessage = ErrorText("Please do not enter numbers")
                            raise TypeError #recognize this error
                        if currentIndex == 4 and userText.lower() not in colors: #if it is the question where the user must input their favorite color, then the usertext (.lower() because the answer can be in capitals) must be in the list I created that is comprised of all secondary/primary colors
                            errorMessage = ErrorText("Please only enter a primary or secondary color (or check your spelling!)")
                            raise TypeError
                    except TypeError:
                        error = True #the below code will not run
                    except Exception: #any oyher kind of error that I cannot anticipate
                        error = True

                    if error == False:
                        if currentIndex == 0:
                            name = userText #this way I can have very easy access to the user's name
                        errorMessage = () #error message is reset to ensure that it doesn't stay on the screen when it does not apply
                        file = open("JOURNEY- Game Receipt",'r')
                        fileContents = file.readlines()
                        file.close()
                        
                        for i in range(len(fileContents)):
                            if fileContents[i] == 'intro questions: incomplete \n':
                                fileContents.insert(i+1+currentLine,f"{attributeList[currentIndex]} {userText} \n") #insert the answer to the question (along with the prompt) after the intro questions part of the game receipt
                                #reasoning behind i+1+currentLine --> with the insert function, the element will be paced before the specified index. I want it to be after the most recent addition. Therefore, I added 1 to the index number (which gets me to the line after the intro questions: incomplete line). Then, in order to make the text appear in the desired order, I also added the currentLine variable (which tracks the number of lines that were previously added) variable, which means that each element is inserted after the previous one.

                        fileWrite(fileContents)

                        userText = "" #reset userText
                        currentLine += 1 #increase by 1 so that it is actually reflective of the amount of additions to the file
                        currentIndex += 1 #the index of the questionList increases by one, meaning the next question on the list will be displayed
                        if currentIndex >= len(questionList): #All of the questions have been asked and we can move to the level selection
                            for i in range(len(fileContents)):
                                if fileContents[i] == 'intro questions: incomplete \n':
                                    fileContents[i] = 'intro questions: complete \n' #it is now complete

                            fileWrite(fileContents)
                            gameState = "level selection"
                            levelSelectionVar()
                elif ev.key == pygame.K_BACKSPACE:
                    userText = userText[0:len(userText)-1] # "deletes" text by cutting off the last term of the string
                elif write == True and introTextRect.width <= 350: #need to make sure that the width of the user text does not surpass the boundary of the text box. If it does, than you can't type anything because this if statement wont run
                    userText += ev.unicode #adds the code of the keys to the userText variables to print out the text

            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...
            #error checking:
            introText = fonts[2].render(f'{userText}', True, (0,0,0))
            introTextRect = introText.get_rect() #need to state this in the main loop so that the width updates with the userText
            introTextRect.topleft = (55,110)

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255,255, 255))
            pygame.draw.rect(mainSurface, (157, 247, 250), (50,100,380,40))
            mainSurface.blit(introText,introTextRect)
            if currentIndex < 7:
                textDisplay(fonts[4],f'{questionList[currentIndex]}',(0,0,0),10,10)
            if currentIndex > 0:
                buttons[2].draw(fonts[1],40,1,"Skip",ev.type)
            if errorMessage != (): #error message is an empty tuple when there is no error.
                errorMessage.draw(fonts[3])
        elif gameState == "level selection":
            #-----------------------------Event Handling-----------------------------------------#
            gameState = buttons[3].click(gameState,"start",ev.type,startVar,downX,downY)

            #these buttons don't need to be saved in a variable because there are no values attributed to them that need to save
            gameState = Button(50,140,100,110).click(gameState,"level 1",ev.type,level1Var,downX,downY)
            gameState = Button(180,140,100,110).click(gameState,"level 2",ev.type,level2Var,downX,downY)
            gameState = Button(310,140,100,110).click(gameState,"level 3",ev.type,level3Var,downX,downY)
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            mainSurface.blit(caveImg, (0,0)) #background image (equivalent to filling the screen with a color)
            mainSurface.blit(levelImg[0], (50,140))
            mainSurface.blit(levelImg[1], (180,140))
            mainSurface.blit(levelImg[2], (310,140))
            mainSurface.blit(webImg, (30,130))
            buttons[3].draw(fonts[1],5,5,"Back to menu",ev.type)
        elif gameState == "level 1":
            #-----------------------------Event Handling-----------------------------------------#
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_UP:
                    charImgRect = [33*2.5,272*2.5,14*2.5,15*2.5] #changes which part of the image will be displayed
                    charPos[0] -= 1 #one row up
                elif ev.key == pygame.K_DOWN:
                    charImgRect = [33*2.5,192*2.5,14*2.5,15*2.5]
                    charPos[0] += 1 #one row down
                if ev.key == pygame.K_RIGHT:
                    charImgRect = [34*2.5,32*2.5,12*2.5,15*2.5]
                    charPos[1] += 1 #one column right
                elif ev.key == pygame.K_LEFT:
                    charImgRect = [34*2.5,112*2.5,12*2.5,15*2.5] #dimensions of character found with microsoft paint
                    charPos[1] -= 1 #one column left
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...
            fmrGameState = "level 1"

            #set up grid list
            gridList = [[] for i in range(gridNum)] #creates 13 blank lists within grid list (representing the total amount of rows)
            for counterOne in range(0, len(gridList), 1):
                for counterTwo in range(0,gridNum*gridWidth,gridWidth): #cycles through all the different starting x positions of the grid squares (each square has a width of 40, meaning that this will be 0,40,80,etc.)
                    gridList[counterOne].append(counterTwo) #add them as new indexes to the list to create a store of the location of all the rows

            charPos = gridBoundaries(gridList,charPos)

            #timer
            if time.time() > futureTime: #the current time has surpassed the future time
                if counter < endCount: #if the end count has not yet been reached
                    counter += 1 #amount of seconds passed that is recorded is increased by 1
                    futureTime = time.time() + delayTime #future time is delayed by another second
                elif counter == endCount: #time goal is reached
                    if showObstacles != [True,True,True]: #if it is equal to [True,True,True], then nothing will happen (there will never be more than 3 mini obstacles)
                        for i in range(0,3,1): #cycles through all indexes of the show obstacles list until it finds that one of them is false. Then that will be switched to true and the list will break to ensure only one is spawned in each time.
                            if showObstacles[i] == False:
                                showObstacles[i] = True
                                break
                        counter = 0 #counter resets
            
            #collision detection between character and main obstacles
            for i in range(1,len(obstacleBody),1):
                if charPos[0] == obstacleBody[i][0] and charPos[1] == obstacleBody[i][1] and frameCount[3] == 0:
                    lives -= 1
                    frameCount[3] = 35
            if frameCount[3] > 0:
                frameCount[3] -= 1 #decrease it by 1, eventually setting it back to 0 - at which point the character can start losing lives again

            #collision detection between character and mini obstacles
            for i in range(0,len(miniObstacles),1):
                if frameCount[4+i] > 0:
                    frameCount[4+i] -= 1
                if charPos[0] == miniObstacles[i][0] and charPos[1] == miniObstacles[i][1] and showObstacles[i] == True and frameCount[4+i] == 0:
                    lives -= 1
                    frameCount[4+i] = 35   
            
            frameCount[0] += 1
            if frameCount[1] == 3: #every three moves the direction changes
                while True: #loops until the computer generates a random number that suits all of the required attributes
                    action = random.randint(0,3)
                    if (obstacleBody[1][0] > obstacleBody[0][0] and action == 0) or (obstacleBody[0][0] > obstacleBody[1][0] and action == 1) or (obstacleBody[1][1] == obstacleBody[0][1]+1 and action == 2) or (obstacleBody[1][1] == obstacleBody[0][1]-1 and action == 3) or (action == 1 and obstacleBody[0][0]-3 < 0) or (action == 0 and obstacleBody[0][0]+3 > len(gridList)-1) or (action == 2 and obstacleBody[0][1]+3 > len(gridList[obstacleBody[0][0]])-1) or (action == 3 and obstacleBody[0][1]-3 < 0): #first four criteria make sure that the first square (which dictates the movement of the main obstacle) does not overlap with the preceeding square. The other parts of the if statement prevent it from going off the screen
                        pass #will continue to loop
                    else:
                        break #that means that the action is okay, and the loop can end
                frameCount[1] = 0 #resets
            if frameCount[0] == 5: #every 5 frames it moves
                frameCount[0] = 0 #set back to 0 in order to make it wait 5 more frames before movement of obstacles
                frameCount[1] += 1

                #Decide the movement for the first square using the "action" variable. The rest of the squares just follow this one.
                if action == 0:
                    obstacleBody[0][0] += 1 
                    direction[0] = "down"
                elif action == 1:
                    obstacleBody[0][0] -= 1
                    direction[0] = "up"
                elif action == 2:
                    obstacleBody[0][1] += 1
                    direction[0] = "right"
                elif action == 3:
                    obstacleBody[0][1] -= 1
                    direction[0] = "left"

                #move all the other squares based on the first one
                for i in range(1,len(obstacleBody),1):
                    #with the direction list (each index corresponding to a different square in the main obstacle), each square moves based on the direction that the previous square is moving in (which is why the index is i-1).
                    if (direction[i-1] == "up" or direction[i-1] == "down") and obstacleBody[i][1] != obstacleBody[i-1][1]: #the square has to be in the same row as the previous one before it actually moves up/down
                        #if the square is in a different row you move it to the same one
                        if obstacleBody[i][1] > obstacleBody[i-1][1]: #if the square is in a row that is to the right of the previous square, it needs to move left
                            obstacleBody[i][1] -= 1
                            direction[i] = "left" #set this square's direction to the one it is currently going in so that this value can them be used for the next square
                        elif obstacleBody[i][1] < obstacleBody[i-1][1]: #if the square is in a row that is to the left of the previous square, it needs to move right
                            obstacleBody[i][1] += 1
                            direction[i] = "right"
                    elif direction[i-1] == "up" and obstacleBody[i][1] == obstacleBody[i-1][1]: #else, if they're in the same row and the direction this square is supposed to follow is up then it actually moves up
                        obstacleBody[i][0] -= 1
                        direction[i] = "up"
                    elif direction[i-1] == "down" and obstacleBody[i][1] == obstacleBody[i-1][1]:
                        obstacleBody[i][0] += 1
                        direction[i] = "down"
                    if (direction[i-1] == "right" or direction[i-1] == "left") and obstacleBody[i][0] != obstacleBody[i-1][0]: #the square has to be in the same column as the previous one before it actually moves right/left
                        #if its in a different column you move it to the same one with the two below if statements
                        if obstacleBody[i][0] > obstacleBody[i-1][0]: 
                            obstacleBody[i][0] -= 1
                            direction[i] = "up"
                        elif obstacleBody[i][0] < obstacleBody[i-1][0]:
                            obstacleBody[i][0] += 1
                            direction[i] = "down"
                    elif direction[i-1] == "right" and obstacleBody[i][0] == obstacleBody[i-1][0]: #can move right now that they're in the same column
                        obstacleBody[i][1] += 1
                        direction[i] = "right"
                    elif direction[i-1] == "left" and obstacleBody[i][0] == obstacleBody[i-1][0]: #can move left now that they're in the same column
                        obstacleBody[i][1] -= 1
                        direction[i] = "left"
                
                #movement for the mini obstacles
                for i in range(0,3,1):
                    if showObstacles[i] == True:
                        miniObstacles[i][random.randint(0,1)] += possibleNum[random.randint(0,1)] #movement in random direction

                    #Boundaries for mini obstacles
                    miniObstacles[i] = gridBoundaries(gridList,miniObstacles[i])

                #token collision detection with character
                if tokenPos[0] == charPos[0] and tokenPos[1] == charPos[1]:
                    score += 1
                    tokenPos = [random.randint(0,12),random.randint(0,12)]

                if lives <= 0:
                    editFile(1,score,name,True)
                    gameState = "end screen"

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255,255,255))

            for counterOne in range(0, len(gridList), 1): #cycles through rows of grid
                for counterTwo in range(0,len(gridList[counterOne]),1): #cycles through all columns of the specified row                 
                    #changes the colors for the squares that belong to the main obstacle/miniobstacles
                    if (counterOne == obstacleBody[0][0] and obstacleBody[0][1] == counterTwo): #this means their positions are the same (same column and row). If they are the same, then the rectangle will be filled in with a color in order to make the obstacle distinguishable
                        fillColor = (255,0,0)
                    elif (counterOne == obstacleBody[2][0] and obstacleBody[2][1] == counterTwo) or (counterOne == obstacleBody[6][0] and obstacleBody[6][1] == counterTwo):
                        fillColor = (0,255,0)
                    elif (counterOne == obstacleBody[1][0] and obstacleBody[1][1] == counterTwo) or (counterOne == obstacleBody[4][0] and obstacleBody[4][1] == counterTwo) or (counterOne == obstacleBody[7][0] and obstacleBody[7][1] == counterTwo):
                        fillColor = (0, 0, 255)
                    elif (counterOne == obstacleBody[3][0] and obstacleBody[3][1] == counterTwo) or (counterOne == obstacleBody[5][0] and obstacleBody[5][1] == counterTwo):
                        fillColor = (80,0,80)
                    elif (counterOne == miniObstacles[0][0] and counterTwo == miniObstacles[0][1] and showObstacles[0] == True) or (counterOne == miniObstacles[1][0] and counterTwo == miniObstacles[1][1] and showObstacles[1] == True) or (counterOne == miniObstacles[2][0] and counterTwo == miniObstacles[2][1] and showObstacles[2] == True):
                        fillColor = (3, 252, 186)
                    else:
                        fillColor = (100,100,100)
                    pygame.draw.rect(mainSurface, (fillColor), (gridList[counterOne][counterTwo],counterOne*gridWidth,gridWidth,gridWidth)) #x value of rectangles --> uses the current row (counterOne) and uses the current column (counterTwo) to find what value the column number represents as an x position. For example, column 1 is represented with an x position of 40. y value of rectangles --> takes the row number and then multiplies it by the length of each row (which is 40 pixels) to find the y position that is associated with it
                    pygame.draw.rect(mainSurface, (0,0,0), (gridList[counterOne][counterTwo],counterOne*gridWidth,gridWidth,gridWidth),1) #draws rectangles but only with outlines (which gives the appearence of grid lines)
                    
                    if counterOne == tokenPos[0] and counterTwo == tokenPos[1]:
                        mainSurface.blit(tokenImg, (gridList[counterOne][counterTwo],counterOne*40)) #image of token is blit in that position
                    if counterOne == charPos[0] and charPos[1] == counterTwo: #0 index of charPos is attributed to rows and 1 index of charPos is attributed to column
                        mainSurface.blit(charImg[0], (gridList[counterOne][counterTwo],counterOne*40), charImgRect)
            textDisplay(fonts[1],f'Lives: {lives}',(255,255,255),420,5)
            textDisplay(fonts[1],f'Score: {score}',(255,255,255),7,5)
        elif gameState == "level 2":
            hitBox = [[puzzlePieces[0][0], puzzlePieces[0][1],puzzlePieces[0][4]-17,puzzlePieces[0][5]-7],[puzzlePieces[1][0]+3, puzzlePieces[1][1]+1,puzzlePieces[1][4]-3,puzzlePieces[1][5]-7],[puzzlePieces[2][0]+7, puzzlePieces[2][1]+1,puzzlePieces[2][4]-12,puzzlePieces[2][5]-2],[puzzlePieces[3][0]+3, puzzlePieces[3][1]+1,puzzlePieces[3][4]-2,puzzlePieces[3][5]-7],[puzzlePieces[4][0]+2, puzzlePieces[4][1]+8,puzzlePieces[4][4]-3,puzzlePieces[4][5]-14],[puzzlePieces[5][0]+8, puzzlePieces[5][1]+2,puzzlePieces[5][4]-12,puzzlePieces[5][5]-3],[puzzlePieces[6][0]+3, puzzlePieces[6][1]+8,puzzlePieces[6][4]-5,puzzlePieces[6][5]-14],[puzzlePieces[7][0]+7, puzzlePieces[7][1]+2,puzzlePieces[7][4]-7,puzzlePieces[7][5]-3],[puzzlePieces[8][0]+2, puzzlePieces[8][1]+3,puzzlePieces[8][4]-8,puzzlePieces[8][5]-5],[puzzlePieces[9][0]+3, puzzlePieces[9][1]+8,puzzlePieces[9][4]-3,puzzlePieces[9][5]-15],[puzzlePieces[10][0]+8, puzzlePieces[10][1]+2,puzzlePieces[10][4]-15,puzzlePieces[10][5]-3],[puzzlePieces[11][0]+3, puzzlePieces[11][1]+7,puzzlePieces[11][4]-3,puzzlePieces[11][5]-14],[puzzlePieces[12][0]+2, puzzlePieces[12][1]+7,puzzlePieces[12][4]-3,puzzlePieces[12][5]-8],[puzzlePieces[13][0]+9, puzzlePieces[13][1]+2,puzzlePieces[13][4]-14,puzzlePieces[13][5]-2],[puzzlePieces[14][0]+2, puzzlePieces[14][1]+8,puzzlePieces[14][4]-2,puzzlePieces[14][5]-8],[puzzlePieces[15][0]+9, puzzlePieces[15][1]+2,puzzlePieces[15][4]-10,puzzlePieces[15][5]-2]] #needs to be in main loop so that values can refresh
            #-----------------------------Event Handling-----------------------------------------#
            if ev.type == pygame.MOUSEBUTTONDOWN:
                for i in range(len(puzzlePieces)):
                    if selected[i] == True: #if the puzzle piece is already selected I don't want any of the below code to run because it should remain following the mouse until it is unselected
                        pass
                    else:
                        if pygame.mouse.get_pos()[0] >= hitBox[i][0] and pygame.mouse.get_pos()[0] <= hitBox[i][0] + hitBox[i][2] and pygame.mouse.get_pos()[1] >= hitBox[i][1] and pygame.mouse.get_pos()[1] <= hitBox[i][1] + hitBox[i][3] and mouseDown == [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,False]: #first check if the mouse has been clicked on the hitbox of the puzzle piece. If it has, then the code for the piecve to be dragged should run. If not, then the mouse is not on a puzzle piece and the code for the player to select pieces should run instead. Secondly, I checked if the indexes of the mouseDown variable are all equal to False so that the player can only move puzzle pieces one at a time
                            #at the moment the mouse is pressed, it will be somewhere inside the rectangle that represents the puzzle piece image. I can't just make the x and y of the mouse be the x and y of the image, because then it would teleport. Instead, I need to caluclate the difference in x positions and y positions of the top corner of the image and the mouse position the instant the player clicks on the image. Then, later on, the image will move based on the coordinates of the mouse in relation to the difference in x and y positions that were recorded before.
                            xMove[i] = pygame.mouse.get_pos()[0] - puzzlePieces[i][0]
                            yMove[i] = pygame.mouse.get_pos()[1] - puzzlePieces[i][1]
                            
                            mouseDown[i] = True #The mouse is down is on the puzzle piece
                            selectMode = False
                        elif selected[i] == False and mouseDown == [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False] and selectMode == False: #need to make sure that mouseDown is all equal to false in order to prevent overlap between selecting&moving pieces. I also need select mode to be False because this ensures that the selection feature will occur one at a time
                            selectMode = True #this is the designated variable for the selection mode
                            
                            #record the mouse x and y position where the mouse pressed down initially
                            xPos = pygame.mouse.get_pos()[0]
                            yPos = pygame.mouse.get_pos()[1]
            elif ev.type == pygame.MOUSEBUTTONUP:
                for i in range(len(puzzlePieces)):
                    if mouseDown[i] == True and hitBox[i][0] > snapPos[i][0] and hitBox[i][0] < snapPos[i][0] + snapPos[i][2] and hitBox[i][1] > snapPos[i][1] and hitBox[i][1] < snapPos[i][1] + snapPos[i][3]: #snaps into its correct position if the mouse is down on the piece and the top left corner of the piece is within the hitbox of its place on the board
                        #x and y position of the puzzle piece is set to snap to its proper position
                        puzzlePieces[i][0] = snapPos[i][0]
                        puzzlePieces[i][1] = snapPos[i][1]
                    mouseDown[i] = False #this is set to false, because the mouse is not down anymore

                    selected[i] = False #is changed to False because, if the mouse is up, it should no longer be selected
            
                    if selectMode == True: #if this is equal to True, then it means the player pressed down to select multiple pieces and then released the mouse --> the pieces hsould therefore now move with the mouse
                        if i == 15: #only changes at the end of the loop so that all the selected pieces can go through this if statement and not just the first index
                            selectMode = False
                        if xPos + pygame.mouse.get_pos()[0]-xPos > hitBox[i][0] and xPos < hitBox[i][0] + hitBox[i][2] and yPos + pygame.mouse.get_pos()[1]-yPos > hitBox[i][1] and yPos < hitBox[i][1] + hitBox[i][3]: #checks which pieces' hitboxes are highlighted by the box created from selectmode
                            if pygame.mouse.get_pos()[0] >= hitBox[i][0] and pygame.mouse.get_pos()[0] <= hitBox[i][0] + hitBox[i][2] and pygame.mouse.get_pos()[1] >= hitBox[i][1] and pygame.mouse.get_pos()[1] <= hitBox[i][1] + hitBox[i][3]: #if the mouse is released on one of the puzzle pieces then the below if stagement will run, which causes a bug. Therefore, I added this in order to prevent that
                                pass
                            else: 
                                selected[i] = True #that piece is "selected"

                                #calculates x and y position relative to the mouse
                                xMove[i] = pygame.mouse.get_pos()[0] - puzzlePieces[i][0]
                                yMove[i] = pygame.mouse.get_pos()[1] - puzzlePieces[i][1]

            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...
            
            fmrGameState = "level 2"

            for i in range(16):
                if mouseDown[i] == True or selected[i] == True: #if the piece is either being dragged or following the mouse because it is selected
                    #move x and y positions based on the displacement of the image in relation to the mouse (xMouse and yMouse) that were recorded when the mouse was intially pressed
                    puzzlePieces[i][0] = pygame.mouse.get_pos()[0] - xMove[i]
                    puzzlePieces[i][1] = pygame.mouse.get_pos()[1] - yMove[i]
            
            if puzzleComplete == [True, True, True, True, True, True, True, True, True, True, True, True, True, True, True, True]: #if puzzle is complete
                timePassed = round(abs(time.time() - previousTime)) #the time it took the player to complete the level is calculated by taking the current time and subtracting it by the time that it was when the level started
                if timePassed <= 30:
                    stars = 3
                elif timePassed <= 180:
                    stars = 2
                elif timePassed <= 300:
                    stars = 1
                else:
                    stars = 0
                gameState = "end screen"
                editFile(2,timePassed,name,True)

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            mainSurface.blit(level2BgImg,(0,0))
            pygame.draw.rect(mainSurface,(237, 217, 192),(110, 50,258,145))

            for i in range(16):
                if selectMode == True: #this setting means that the user is in the process of selecting multiple pieces so I want to draw the outline of a rectangle to make it clear what the boundaries are
                    pygame.draw.rect(mainSurface,(74, 237, 226),(xPos, yPos,pygame.mouse.get_pos()[0]-xPos,pygame.mouse.get_pos()[1]-yPos),2)
                mainSurface.blit(puzzle1, (puzzlePieces[i][0], puzzlePieces[i][1]), [puzzlePieces[i][2], puzzlePieces[i][3],puzzlePieces[i][4], puzzlePieces[i][5]]) #blit all the puzzle pieces to the screen
                if puzzlePieces[i][0] == snapPos[i][0] and puzzlePieces[i][1] == snapPos[i][1]:
                    puzzleComplete[i] = True
                else:
                    puzzleComplete[i] = False
            
        elif gameState == "level 3":      
            #-----------------------------Event Handling-----------------------------------------#
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_a:
                    bulletDirection = "left"
                if ev.key == pygame.K_d:
                    bulletDirection = "right"
                if ev.key == pygame.K_w:
                    bulletDirection = "up"
                if ev.key == pygame.K_UP and (charPos[1] == groundLevel or (charPos[0] >= 380 and charPos[0] <= 428 and charPos[1] >= 190-37.5)): #the up arrow will only be recorded as down if the character is at ground level (meaning they can jump) or are on the ladder
                    keyDown[2] = True
                elif ev.key == pygame.K_DOWN:
                    keyDown[3] = True
                    if frameCount[4] == -1 and (charPos[0] >= 380 and charPos[0] <= 428 and charPos[1] >= 190-37.5) == False: #frameCount[4] is set up to make sure there are a certain amount of frames in between whent he user is able to shoot. This if statement cannot run if the user is on the ladder, because then they shouldn't be able to shoot
                        #index bulletNum just allows me to cycle through the whole list. It starts at 0, and each time the user shoots, it passes on to the next index (allowing multiple bullets to be shoot to the screen at the sane time)
                        bulletShow[bulletNum] = True #bullet should be displayed
                        bullets[bulletNum] = Bullet(charPos[0],charPos[1],bulletDirection) #direction needs to be created with the object so that changing the direction doesn't change the direction of bullets that were already shot
                        frameCount[4] = 0
                        bulletNum += 1
                if ev.key == pygame.K_RIGHT:
                    keyDown[0] = True
                elif ev.key == pygame.K_LEFT:
                    keyDown[1] = True
            elif ev.type == pygame.KEYUP:
                if ev.key == pygame.K_UP:
                    keyDown[2] = False
                elif ev.key == pygame.K_DOWN:
                    keyDown[3] = False
                if ev.key == pygame.K_RIGHT:
                    keyDown[0] = False
                elif ev.key == pygame.K_LEFT:
                    keyDown[1] = False

            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...
            #set up rectangless for collision detection
            fmrGameState = "level 3"

            bossRect = pygame.Rect(bossPos[0],bossPos[1],57,140)
            charRect = pygame.Rect(charPos[0],charPos[1], 12*scale[0],15*scale[0])

            for i in range(5,7,1):
                if frameCount[i] > 0:
                    frameCount[i] -= 1
            
            #set up which ground is the platform
            groundLevel = 440-37.5 #will always default to the main ground if nothing is changed from the for loop below
            for counter in range (0,6,3):
                if charPos[0]+30 > groundList[counter] and charPos[0] < groundList[counter+1] and charPos[1] <= groundList[counter+2]-37.5:
                    groundLevel = groundList[counter+2]-37.5
                    break
            
            #character jumping and movement up the ladder
            if charPos[0] >= 380 and charPos[0] <= 428 and charPos[1] >= 190-37.5: #if character is on ladder
                if keyDown[2] == True: #if up arrow is dowm/pressed
                    charPos[1] -= 4
                if keyDown[3] == True and charPos[1]+4 < 410-37.5: #if down arrow is dowm/pressed. Also checks if, when 4 is added to the y position of the character, it will be above the ground level (if not the if statement wont run in order to prevent the user from going below the grounf)
                    charPos[1] += 4
            else: #user is not on ladder
                if keyDown[2] == True and jumping == False: #user is not already in the process of jumping and 
                    charSpeed[1] = -15
                    jumping = True

                #jumping mechanism
                charPos[1] += charSpeed[1]
                if charPos[1] >= groundLevel:
                    charPos[1] = groundLevel
                    charSpeed[1] = 0
                    jumping = False
                else:
                    charSpeed[1] += 1

            #character movement
            if keyDown[0] == True:
                charDirection = "right"
                charPos[0] += charSpeed[0]
            if keyDown[1] == True:
                charDirection = "left"
                charPos[0] -= charSpeed[0]
            
            #x boundaries for ladder
            if charPos[0] >= 380 and charPos[0] <= 428 and charPos[1] < 210 and groundLevel != 190-37.5:
                if charPos[0] < 380+4:
                    charPos[0] += charSpeed[0]
                if charPos[0] > 428-4:
                    charPos[0] -= charSpeed[0]
            else:
                #x boundaries for map
                if charPos[0] > 468: #direction is right
                    charPos[0] -= charSpeed[0] #direction moves left, which neutralizes the right movement (meaning there is no movement)
                if charPos[0] < -12:
                    charPos[0] += charSpeed[0]
                if (groundLevel == 440-37.5 and charPos[1]+30 > 410 and (charPos[0]+30) >= 350 and keyDown[0] == True):
                    charPos[0] -= charSpeed[0]
                if (charPos[1] > 190 and charPos[1] < 210 and (charPos[0]+30) >= 200 and keyDown[0] == True):
                    charPos[0] -= charSpeed[0]

                #y boundaries for the bottom of the platform
                if charPos[1] < 210 and charPos[1] > 190 and groundLevel == 410-37.5 and charPos[0] > 200:
                    charSpeed[1] = 0 #speed resets
                    charPos[1] = 210 # set to the bottom of the platform
            
            #ball movement and collision detection
            for counter in range(0,3,1):
                ballList[counter].movement() #all balls move
                if ballList[counter].show == True:
                    if frameCount[11+counter] > 0:
                        frameCount[11+counter] -= 1
                    if charRect.colliderect(pygame.Rect(ballList[counter].x-ballList[counter].radius,ballList[counter].y-ballList[counter].radius,ballList[counter].radius*2,ballList[counter].radius*2)) and frameCount[11+counter] == 0: #create a rectangle for the circle and see if the character's hitbox collides with it
                        lives -= 1
                        frameCount[11+counter] = 100
            
            #events that occur based on the boss health (which represent the different stages of the level)
            if bossHealth >= 66:
                frameCount[0] += 1
                if frameCount[0] == 600:
                    bossPos[0], bossPos[1] = bossPositions[random.randint(0,3)] #randomly spawns afround the map
                    frameCount[0] = 0
            elif bossHealth >= 33:
                #set up variables, will only happen at the beginning of this stage due to the framecount
                if frameCount[1] == 0:
                    bossPos = [0,300]
                    bossSpeed = 0
                    bossDirection = ["up","right"]
                    ballList[2].show = False
                frameCount[1] = 1
                
                bossPos[1] += bossSpeed
                if bossPos[1] < 20:
                    bossSpeed = 0 #reset the speed
                    bossDirection[0] = "down" #will start going down
                elif bossPos[1] >= 300:
                    bossSpeed = 0
                    bossDirection[0] = "up"
                
                if bossPos[0] <= 0:
                    bossDirection[1] = "right"
                elif bossPos[0] >= 100:
                    bossDirection[1] = "left"

                #move boss based on direction it is going in
                if bossDirection[0] == "up":
                    bossSpeed -= 0.2
                else:
                    bossSpeed += 0.2
                

                if bossDirection[1] == "right":
                    bossPos[0] += 1
                elif bossDirection[1] == "left":
                    bossPos[0] -= 1
                
                if frameCount[3] > 0:
                    frameCount[3] -= 1
                frameCount[2] += 1
                if frameCount[2] == 400:
                    frameCount[2] = 0
            else:
                if frameCount[1] == 1:
                    bossPos = [0,300]
                    ballList[1].show = False
                frameCount[2] += 1
                if frameCount[2] == 400:
                    frameCount[2] = 0
                if frameCount[7] > 0:
                    frameCount[7] -= 1
                if frameCount[7] == 0:
                    #mob movement and variable initialization
                    for i in range(0, 4,1): #cycles through the list and turns the "show" into True for whichever one it comes accross first in order to effectively spawn it in. By setting it up like this, there will never be more than 4 mobs at a time.
                        if mob[i].show == False:
                            mob[i].show = True
                            mob[i].health = 20
                            mob[i].end = 35
                            break
                    frameCount[7] = 800
                
                #bullets
                for i in range(0,4,1):
                    if mob[i].show == True:
                        mob[i].movement()
                        for j in range(0,20,1):
                            if bulletShow[j] == True: #if it is meant to be displayed to the screen
                                if (pygame.Rect(bullets[j].x,bullets[j].y,40,40)).colliderect(pygame.Rect(mob[i].x,mob[i].y,2.5*13,2.5*15)):
                                    mob[i].end -= 1.75
                                    mob[i].health -= 1
                                    bulletShow[j] = False
                                    if mob[i].health <= 0:
                                        mob[i].show = False
                        #collision detection between mobs and character
                        if frameCount[8+i] > 0:
                            frameCount[8+i] -= 1
                        if charRect.colliderect(pygame.Rect(mob[i].x,mob[i].y,2.5*13,2.5*15)) and frameCount[8+i] == 0:
                            lives -= 1
                            frameCount[8+i] = 60
            #collision detection between boss and character
            if bossRect.colliderect(charRect) and frameCount[5] == 0:
                lives -= 1
                frameCount[5] = 60

            #collision detection for bullets
            if bossHealth > 0:
                for i in range(0, 20,1):
                    if bulletShow[i] == True:
                        #collision detection between bullets and boss
                        if bossRect.colliderect(pygame.Rect(bullets[i].x,bullets[i].y,40,40)) == True:
                            bossHealth -= 1
                            end -= 2 #200/100 is 2, therefore each time the boss looses one life it is equivalent to 2 of the lines drawn to represent the boss health. By making the end condition 2 lower, 2 less lines will be drawn
                            bulletShow[i] = False
                        if((bullets[i].x > 480 or bullets[i].x < 0 or bullets[i].y < 0) or (bullets[i].x+40 > 200 and bullets[i].y <= 190 and charPos[1] > 190)): #if bullets are off of the map or above the bottom of the platform
                            bulletShow[i] = False
            else:
                #game over
                editFile(3,0,name,True)
                gameState = "win screen"
            

            if bulletNum > 19: #bulletNum will cycle through index 0-19 of the bullets list. This allows new bullets to be shot at new indexes while the bullets that are still moving will still be shown
                bulletNum = 0 #resets. there is no reason to have an infinite list.
            if (frameCount[4] > -1): #creates a delay so that the player can't just spam bullets
                frameCount[4] += 1
                if (frameCount[4] > 11):
                    frameCount[4] = -1

            if keyDown[0] == True or keyDown[1] == True: #if the character is moving
                charIndex = 1 #corresponds to moving image
                charAnimation(8,charIndex,66,[33*2.5,32*2.5,14*2.5,15*2.5])
            else:
                charIndex = 0 #corresponds to idle image
                charAnimation(4,charIndex,68,[34*2.5,32*2.5,12*2.5,15*2.5])

            if lives <= 0:
                editFile(3,0,name,False) #for the score and global highscore parameters, I just put 0 because I dont need them
                gameState = "lose screen"

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255, 255, 255))
            
            #boss health bar
            pygame.draw.rect(mainSurface,(255,0,0),(150,20,200,21))
            for counter in range(0,int(end),1): #lines are drawn at every pixel and therefore form a solid bar
                pygame.draw.line(mainSurface, (0,255,0), (150+counter, 20), (150+counter, 40), 1)

            textDisplay(fonts[1],f'Lives: {lives}',(0,0,0),380,5)

            pygame.draw.rect(mainSurface, (0,0,0), (0,440,480,40))
            pygame.draw.rect(mainSurface, (0,0,0), (200,190,280,20))
            pygame.draw.rect(mainSurface, (0,0,0), (350,410,130,30))

            #drawing ladder
            pygame.draw.rect(mainSurface, (4, 156, 186), (400,190,10,220))
            pygame.draw.rect(mainSurface, (4, 156, 186), (430,190,10,220))
            for counter in range(0,220,20):
                pygame.draw.rect(mainSurface, (4, 156, 186), (410,195+counter,20,10))

            #draw and collision detection for laser
            if frameCount[2] >= 300: #300 frames must pass before the laser is drawn
                pygame.draw.line(mainSurface, (255,0,0), (bossPos[0]+10,bossPos[1]+80), (480,bossPos[1]+80), 5)
                if frameCount[3] == 0 and bossPos[1]+80 >= charPos[1] and bossPos[1]+80 <= charPos[1] +(15*2.5): #checks if the y position of the line is between the y position of the character's hitbox, meaning it is touching the character's hitbox
                    lives -= 1
                    frameCount[3] = 50

            #draw the balls
            for counter in range(0,3,1):
                ballList[counter].draw()

            #draw boss to screen
            if bossHealth >= 66:
                if (bossPos[0], bossPos[1]) == bossPositions[0] or (bossPos[0], bossPos[1]) == bossPositions[1]:
                    mainSurface.blit(bossImgRight, (bossPos[0],bossPos[1]))
                else:
                    mainSurface.blit(bossImgLeft, (bossPos[0],bossPos[1]))
            else:
                mainSurface.blit(bossImgRight, (bossPos[0],bossPos[1]))

            #draw bullets to screen
            for i in range(0, 20, 1):
                if (bulletShow[i] == True):
                    bullets[i].move()
                    bullets[i].display(bulletImg)

            #draw mobs to screen
            for i in range(0,4,1):
                if mob[i].show == True:
                    mob[i].display(mobImg)

            #draw character to screen
            tempSurface = pygame.Surface((charImgRect[charIndex][2], charImgRect[charIndex][3])) #Make a temp Surface using the width and height of the rect
            tempSurface.fill((1,255,1))
            tempSurface.set_colorkey((1,255,1)) #Set the color green (1,255,1) to be transparent
            tempSurface.blit(charImg[charIndex], (0,0), charImgRect[charIndex])
            if charDirection == "left":
                tempSurface = pygame.transform.flip(tempSurface,True,False)
            mainSurface.blit(tempSurface, (charPos[0],charPos[1]))
        elif gameState == "end screen":
            #-----------------------------Event Handling-----------------------------------------#
            gameState = buttons[5].click(gameState,"start",ev.type,startVar,downX,downY)
            if fmrGameState == "level 1":
                gameState = buttons[6].click(gameState,"level 1",ev.type,level1Var,downX,downY)
            elif fmrGameState == "level 2":
                gameState = buttons[6].click(gameState,"level 2",ev.type,level2Var,downX,downY)
            if fmrGameState == "level 1":
                gameState = buttons[7].click(gameState,"level 2",ev.type,level2Var,downX,downY)
            elif fmrGameState == "level 2":
                gameState = buttons[7].click(gameState,"level 3",ev.type,level3Var,downX,downY)
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255, 255, 255))
            if fmrGameState == "level 1":
                textDisplay(fonts[1],f'Score: {score}',(0,0,0),170,140)
            elif fmrGameState == "level 2":
                for i in range(0,stars,1):
                    mainSurface.blit(starImg,((70+(120*i)),120)) #add 120 times i to x each time. First you have to add 100 (the width of the image) times i, then you should increase it by an arbitrary amount to create some space between the stars (20). The added amount needs to be multiplied by i because i records how many stars have been drawn so far, and therefore if one has already been added we want the new star to be an equal distance away from it. 70 represents the starting x position of the first star
            
            buttons[5].draw(fonts[1],5,5,"Back to menu",ev.type)
            buttons[6].draw(fonts[1],5,5,"Play again",ev.type)
            buttons[7].draw(fonts[1],5,5,"Next level",ev.type)


            textDisplay(fonts[0],'lEVEL COMPLETE',(34, 156, 95),70,20)
        elif gameState == "win screen":
            #-----------------------------Event Handling-----------------------------------------#
            gameState = buttons[8].click(gameState,"start",ev.type,startVar,downX,downY)
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255, 255, 255))

            buttons[8].draw(fonts[1],5,5,"Back to menu",ev.type)

            textDisplay(fonts[0],'YOU WIN!',(81, 184, 94),120,20)
        elif gameState == "lose screen":
            #-----------------------------Event Handling-----------------------------------------#
            gameState = buttons[5].click(gameState,"start",ev.type,startVar,downX,downY)
            gameState = buttons[6].click(gameState,"level 3",ev.type,level3Var,downX,downY)
            #-----------------------------Program Logic---------------------------------------------#
            # Update your game objects and data structures here...

            #-----------------------------Drawing Everything-------------------------------------#
            # We draw everything from scratch on each frame.
            # So first fill everything with the background color
            mainSurface.fill((255, 255, 255))
            
            buttons[5].draw(fonts[1],5,5,"Back to menu",ev.type)
            buttons[6].draw(fonts[1],5,5,"Play again",ev.type)

            textDisplay(fonts[0],'YOU LOSE',(194, 37, 2),120,20)

        # Now the surface is ready, tell pygame to display it!
        pygame.display.flip()

        clock.tick(60) #Force frame rate to be slower

    pygame.quit() #Once we leave the loop, close the window.

main()