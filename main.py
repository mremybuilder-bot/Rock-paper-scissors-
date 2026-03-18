import pygame
import random
class Button():
    def __init__(self,x,y,position,width,height):
        self.x=x
        self.y=y
        self.position=position
        self.width=width
        self.height=height
    def click(self,position):
        self.position=pygame.mouse.get_pos()
        if self.position[0]>self.x and self.position[0]<self.x+self.width:
            if self.position[1]>self.y and self.position[1]< self.y+self.height:
                return True
        return False
class rpsgame():
    def __init__(self):
        pygame.init()
        self.screen=pygame.display.set_mode((960,640))
        pygame.display.set_caption("Rock Paper Scissors")
        self.bg=pygame.image.load("background.jpg")
        self.rbutton=pygame.image.load("r_button.png").convert_alpha()
        self.pbutton=pygame.image.load("p_button.png").convert_alpha()
        self.sbutton=pygame.image.load("s_button.png").convert_alpha()
        self.chooserock=pygame.image.load("rock.png").convert_alpha()
        self.choosepaper=pygame.image.load("paper.png").convert_alpha()
        self.choosescissors=pygame.image.load("scissors.png").convert_alpha()
        self.screen.blit(self.bg,(0,0))
        self.screen.blit(self.rbutton,(20,500))
        self.screen.blit(self.pbutton,(330,500))
        self.screen.blit(self.sbutton,(640,500))
        self.rockbutton=Button(30,520,(30,520),300,140)
        self.paperbutton=Button(340,520,(340,520),300,140)
        self.scissorsbutton=Button(640,520,(640,520),300,140)
        self.font=pygame.font.SysFont("Arial",90)
        self.text=self.font.render(f" ",True,(255,255,255))
        self.plscore=0
        self.pcscore=0
    def player(self):
        if self.rockbutton.click(30):
            self.poption="rock"
            self.screen.blit(self.chooserock,(120,200))
        elif self.paperbutton.click(340):
            self.poption="paper"
            self.screen.blit(self.choosepaper,(120,200))
        elif self.scissorsbutton.click(640):
            self.poption="scissors"
            self.screen.blit(self.choosescissors,(120,200))
        return self.poption
    def computer(self):
        self.pcrandomchoice=""
        option=["rock","paper","scissors"]
        pcchoice=random.choice(list(option))
        if pcchoice=="rock":
            self.pcrandomchoice="rock"
            pcchoice=self.chooserock
        elif pcchoice=="paper":
            self.pcrandomchoice="paper"
            pcchoice=self.choosepaper
        else:
            self.pcrandomchoice="scissors"
            pcchoice=self.choosescissors
        pcoption=self.screen.blit(pcchoice,(600,200))
        return pcchoice
    def playerscorecache(self):
        self.plscore=0
        self.pcscore=0
        pl=self.poption
        pc=self.pcrandomchoice
        if pl=="rock" and pc=="paper" or pl=="scissors" and pc=="rock" or pl=="paper" and pc=="scissors":
            self.pcscore+=1
        elif pl==pc:
            pass
        else:
            self.plscore+=1
        return self.plscore
    def pcscorecache(self):
        self.pcscore=0
        self.pcscore=0
        pl=self.poption
        pc=self.pcrandomchoice
        if pl=="rock" and pc=="paper" or pl=="scissors" and pc=="rock" or pl=="paper" and pc=="scissors":
            self.pcscore+=1
        elif pl==pc:
            pass
        else:
            self.plscore+=1
        return self.pcscore
    def imagereset(self):
        self.screen.blit(self.text,(330,0))
        self.text=self.font.render("",True,(0,0,0))
        self.screen.blit(self.bg,(0,0))
        self.screen.blit(self.rbutton,(20,500))
        self.screen.blit(self.pbutton,(330,500))
        self.screen.blit(self.sbutton,(640,500))
    def gameloop(self):
        run=True
        clock=pygame.time.Clock()
        rpsgame1=rpsgame()
        while run:
            pygame.display.update()
            self.screen.blit(self.text,(330,0))
        for event in pygame.get():
            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.MOUSEBUTTONDOWN:
                if self.rockbutton.click(30) or self.paperbutton.click(340) or self.scissorsbutton.click(640):
                    rpsgame1.imagereset()
                    rpsgame1.player()
                    rpsgame1.computer()
                    self.plscore+=rpsgame1.playerscorecache()
                    self.pcscore+=rpsgame1.pcscorecache()
                    self.text=self.font.render(f"{self.pcscore} : {self.plscore}",True,(255,255,255))
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()
game=rpsgame()
game.gameloop()