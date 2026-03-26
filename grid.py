import pygame as py
import numpy as np

import json

class Grid:
    def __init__(self, row, col, cellSize, screen):
        self.row = row
        self.col = col
        self.cellSize = cellSize

        self.screen = screen

        with open("colors.json", 'r') as fp:
            self.color = json.load(fp)

        self.grid = np.zeros((self.row, self.col), dtype=np.int16) # initialize the grid
    
    #prints the grid
    def print(self):
        print(self.grid)

    #draw the 
    def draw(self):
        for i in range(self.row):
            for j in range(self.col):
                value = self.grid[i,j]
                py.draw.rect(self.screen, self.color[str(value)], (i*self.cellSize+1,j*self.cellSize+1, self.cellSize-1, self.cellSize-1))
    
    # return a tuple [x,y]
    def getPosition(self, x,y):
        row = x // self.cellSize
        col = y // self.cellSize
        return (row, col)

    def setValue(self, position, value):
        self.grid[*position] = value
    
    def reset(self):
        self.grid = np.zeros((self.row, self.col), dtype=np.int16)