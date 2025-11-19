import pygame
import random
from pygame.locals import *

class World:
    def __init__(self, height, width, id):
        self.height = height
        self.width = width
        self.block_h = 50
        self.block_w = 50
        self.blocks = [[0]*width]*height
        self.offset = (0, 0)
        self.id = id
        self.surface = pygame.Surface((self.width*50, self.height*50), pygame.SRCALPHA)
        self.init_world()

    #Import existing world line by line into this world's blocks
    def importWorld(self, filename):
        with open(filename) as world_file:

            #Split and convert string format to int and save to arrays
            world_load = []
            for line in world_file:
                world_load.append([int(block) for block in line.split(",")[:-1]])
            self.blocks = world_load
            self.init_world()

    #Save the existing world into a specific ID txt file
    def saveWorld(self):

        worldID = random.randint(0,2000000)
        with open(f"../worlds/world_{worldID}.txt", "w") as f:
            for line in self.blocks:
                string = ""
                for block in line:
                    string += str(block) + ","
                string += "\n"
                f.write(string)

    #Print the blocks array of the world
    def printBlocks(self):
        print(self.blocks)

    def init_world(self):
        for y in range(self.height):
            for x in range(self.width):
                self.render_block(x, y)
        
    #Render each block according to its value
    def render(self, surface):
        surfaceDim = surface.get_size()
        x = surfaceDim[0]/2 + self.offset[0]
        y = surfaceDim[1]/2 + self.offset[1]
        position = self.surface.get_rect(center=(x,y))
        surface.blit(self.surface, position)

    def render_block(self, x, y) -> None:
        pos_x = self.block_w * x
        pos_y = self.block_h * y
        match self.blocks[y][x]:
            case 0:
                pygame.draw.rect(self.surface, "blue", (pos_x, pos_y ,self.block_w,self.block_h))
            case 1:
                pygame.draw.rect(self.surface, "gray", (pos_x, pos_y ,self.block_w,self.block_h))
            case _:
                raise Exception("Not a valid block type")

    def set_offset(self, offset):
        self.offset = offset
