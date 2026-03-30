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

        self.__grid = np.zeros((self.row, self.col), dtype=np.int16) # initialize the grid
    
    #prints the grid
    def print(self):
        print(self.__grid)

    #draw the 
    def draw(self):
        for i in range(self.row):
            for j in range(self.col):
                value = self.__grid[i,j]
                py.draw.rect(self.screen, self.color[str(value)], (i*self.cellSize+1,j*self.cellSize+1, self.cellSize-1, self.cellSize-1))
    
    # return a tuple [x,y]
    def getPosition(self, x,y):
        row = x // self.cellSize
        col = y // self.cellSize
        return (row, col)

    def setValue(self, position, value):
        if 0 <= position[0] < self.row and 0 <= position[1] < self.col:
            self.__grid[*position] = value
    
    def reset(self):
        self.__grid = np.zeros((self.row, self.col), dtype=np.int16)
    
    def center(self, grid=None):
        if grid is None:
            grid = self.__grid
        coord = np.argwhere(grid > 0)
        if coord.size == 0: # returns original grid
            return grid 
        
        y_min, x_min = coord.min(axis=0)
        y_max, x_max = coord.max(axis=0)

        digit = grid[y_min:y_max+1, x_min:x_max+1]

        H,W = grid.shape
        h,w = digit.shape

        y_offset = (H-h)//2
        x_offset = (W-w)//2

        new_grid = np.zeros((self.row, self.col), dtype=grid.dtype)
        new_grid[y_offset:y_offset+h, x_offset:x_offset+w] = digit
        
        return new_grid
    
    # 16x16 only
    def setGrid(self, new_grid):
        if self.__grid.shape == new_grid.shape:
            self.__grid = new_grid

    # reutrns 16x16 only
    def getGrid(self, flatten=False, centered=False, reset=False):
        output = self.__grid.copy()
        
        if centered:
            output = self.center(grid=output)
        
        if flatten:
            output = output.flatten()
        
        if reset:
            self.reset() # resets self.__grid

        return output