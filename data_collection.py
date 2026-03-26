import pygame as py
import pandas as pd

from grid import Grid

class DataCollection:
    def __init__(self):
        py.init()
        self.screen = py.display.set_mode((800,800))

        self.grid = Grid(16,16,50, self.screen)
        
        # read data.csv if available
        self.header = [i for i in range(0,256)] + ['number']
        try:
            self.df = pd.read_csv("data.csv")
            self.df.columns = self.header
        except:
            
            self.df = pd.DataFrame(columns=self.header)

        self.data = []

        self.number = 0

    
    def save(self):
        # new temporary data frame
        df = pd.DataFrame(self.data, columns=self.header)
        # merge with the main data frame
        self.df = pd.concat([self.df, df], ignore_index=True)

        self.df.to_csv("data.csv", index=False)

    
    def mainloop(self):

        self.run = True

        while self.run:
            mouse_pos = py.mouse.get_pos()
            py.display.set_caption("Number: "+str(self.number))
            for event in py.event.get():
                if event.type == py.QUIT:
                    self.run = False
                
                if event.type == py.KEYDOWN:
                    if event.key == py.K_a:
                        self.grid.print()
                    if event.key == py.K_SPACE:
                        self.grid.reset()
                    if event.key == py.K_q:
                        self.save()
                        self.data = []
                        self.grid.reset()
                    if event.key == py.K_w:
                        row = list(self.grid.grid.flatten()) + [self.number]
                        self.data.append(row)
                        self.grid.reset()
                    
                    if py.K_0 <= event.key <= py.K_9:
                        self.number = event.key-py.K_0
                    
            
            if py.mouse.get_pressed()[0]:
                pos = self.grid.getPosition(*mouse_pos)
                self.grid.setValue(pos, 1)

            self.screen.fill((255,255,255))
            self.grid.draw()
            py.display.update()

if __name__ == "__main__":
    app = DataCollection()
    app.mainloop()