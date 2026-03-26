import pygame as py

from grid import Grid

class Main:
    def __init__(self):
        py.init()
        self.screen = py.display.set_mode((800,800))

        self.grid = Grid(16,16,50, self.screen)

    def mainloop(self):

        self.run = True

        while self.run:
            mouse_pos = py.mouse.get_pos()
            for event in py.event.get():
                if event.type == py.QUIT:
                    self.run = False
                
                if event.type == py.KEYDOWN:
                    if event.key == py.K_a:
                        self.grid.print()
                    if event.key == py.K_SPACE:
                        self.grid.reset()
                    
            
            if py.mouse.get_pressed()[0]:
                pos = self.grid.getPosition(*mouse_pos)
                self.grid.setValue(pos, 1)

            self.screen.fill((255,255,255))
            self.grid.draw()
            py.display.update()

if __name__ == "__main__":
    app = Main()
    app.mainloop()