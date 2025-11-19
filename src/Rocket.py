import pygame
import math

class Rocket:

    def __init__(self, id):

        #Object Params
        self.id = id
        self.size = (50, 150)
        self.surface = pygame.Surface((self.size[0], self.size[1]), pygame.SRCALPHA)
        self.thrusters = {"right": 0, "left":0}

        #Physics Related
        self.angle = 0
        self.pos = (0.0,0.0) #x, y
        self.velocity = [0.0,0.0] #Vx , Vy
        self.acceleration = [0.0,0.0] #Ax, Ay, Aw (leaving this out for now)
        self._acceleration_rate = 0.05
        self._max_velocity = 7
        self._thruster_angle = 25

        #Initial functions
        self.drawRocket()

    def getPos(self):
        return self.pos

    def getSize(self):
        return self.size

    def getVelocity(self):
        return self.velocity

    def getAcceleration(self):
        return self.acceleration

    def getAngle(self):
        return self.angle

    def setPos(self, pos):
        self.pos = pos

    def setSize(self, size):
        self.size = size

    def setVelocity(self, velocity):
        self.velocity = velocity

    def setAcceleration(self, acceleration):
        self.acceleration = acceleration

    def setAngle(self, angle):
        self.angle = angle

    def addAngle(self):
        self.angle += 4

    def subAngle(self):
        self.angle -= 4

    def setThruster_L(self, state):
        self.thrusters["left"] = state

    def setThruster_R(self, state):
        self.thrusters["right"] = state

    def render(self, surface):
        #Get Surface Dimensions
        surfaceDim = surface.get_size()
        x = surfaceDim[0]/2
        y = surfaceDim[1]/2

        self.drawThrusters()
        rotated = pygame.transform.rotate(self.surface, self.angle)
        position = rotated.get_rect(center=(x,y))

        velocity = pygame.Surface((self.size[0], self.size[1]), pygame.SRCALPHA)
        self.drawVelocity(velocity)
        v_pos = velocity.get_rect(center=(x,y))
        surface.blit(rotated, position)
        surface.blit(velocity,v_pos)

    def drawRocket(self):
        pygame.draw.ellipse(self.surface, "red",(0,0,self.size[0],self.size[1]))
        pygame.draw.polygon(self.surface, "grey", [(0,140),(15, 150) ,(15,140), (10, 130)])
        pygame.draw.polygon(self.surface, "grey", [(50,140),(35, 150) ,(35,140), (40, 130)])
        pygame.draw.circle(self.surface, "grey" , (25, 50) , 10)
        pygame.draw.circle(self.surface, "blue" , (25, 50) , 7)
        pygame.draw.circle(self.surface, "grey" , (25, 90) , 10)
        pygame.draw.circle(self.surface, "blue" , (25, 90) , 7)

    def drawThrusters(self):
        if (self.thrusters["left"] == 1):
            pygame.draw.polygon(self.surface, "orange", [(0,140), (15,150), (0,150)])
        else:
            pygame.draw.polygon(self.surface, "blue", [(0,140), (15,150), (0,150)])

        if (self.thrusters["right"] == 1):
            pygame.draw.polygon(self.surface, "orange", [(50,140), (35,150), (50,150)])
        else:
            pygame.draw.polygon(self.surface, "blue", [(50,140), (35,150), (50,150)])

    def drawVelocity(self, surface):
        v = self.getVelocity()
        x = 10 * v[0]
        y = 10 * v[1]
        pygame.draw.line(surface, "green", (25, 75), (25, 75 - y), width=2)
        pygame.draw.line(surface, "purple", (25, 75), (25 - x, 75), width=2)

    def update(self):
        a = self.getAcceleration()
        v = self.getVelocity()
        p = self.getPos()
        degrees = self.getAngle()
        theta = math.pi * degrees / 180
        thrusters = self.thrusters

        update_degrees = degrees
        if thrusters["right"] and thrusters["left"]:
            ax = math.sin(theta) * self._acceleration_rate * 1.4
            ay = math.cos(theta) * self._acceleration_rate * 1.4
        elif thrusters["right"]:
            angle = theta + self._thruster_angle
            ax = math.sin(angle) * self._acceleration_rate
            ay = math.cos(angle) * self._acceleration_rate
            update_degrees = degrees - 4
        elif thrusters["left"]:
            angle = theta - self._thruster_angle
            ax = math.sin(angle) * self._acceleration_rate
            ay = math.cos(angle) * self._acceleration_rate
            update_degrees = degrees + 4
        else:
            ax = 0
            ay = 0

        update_x = p[0] + v[0]
        update_y = p[1] + v[1]
        update_vx = a[0] + v[0]
        update_vy = a[1] + v[1]

        update_vx = min(update_vx, self._max_velocity) if update_vx > 0 else max(update_vx, -self._max_velocity)
        update_vy = min(update_vy, self._max_velocity) if update_vy > 0 else max(update_vy, -self._max_velocity)

        self.setAngle(update_degrees)
        self.setAcceleration([ax, ay])
        self.setVelocity([update_vx, update_vy])
        self.setPos((update_x, update_y))

        
