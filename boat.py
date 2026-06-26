import pygame


class Boat:

    def __init__(self, image_path):

        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (340, 210))

        self.side = "left"

        self.left_x = 150
        self.right_x = 510
        self.y = 365

        self.speed = 4
        self.moving = False
        self.target_x = self.left_x
        self.current_x = self.left_x

        self.passengers = []
        self.capacity = 2



    def draw(self, screen):

        x, y = self.get_position()
        screen.blit(self.image, (x, y))

    def get_position(self):

        if self.side == "left":
            return self.left_x, self.y

        return self.right_x, self.y

    def is_clicked(self, pos):

        x, y = self.get_position()

        boat_rect = pygame.Rect(
            x + 40,
            y + 50,
            250,
            90
        )

        return boat_rect.collidepoint(pos)

    def add_passenger(self, character):

        if len(self.passengers) < self.capacity:

            self.passengers.append(character)
            character.selected = False
            character.side = "boat"

            self.update_passenger_positions()

            return True

        return False

    def update_passenger_positions(self):

        boat_x, boat_y = self.get_position()

        positions = [
            (boat_x + 80, boat_y + 30),
            (boat_x + 140, boat_y + 30)
        ]

        for index, passenger in enumerate(self.passengers):
            passenger.move_to(
                positions[index][0],
                positions[index][1]
            )

    def move(self):

        if self.moving:
            return

        if self.side == "left":
            self.target_x = self.right_x
            self.side = "right"
        else:
            self.target_x = self.left_x
            self.side = "left"

        self.moving = True
    
    def update(self):

        if self.moving:

            if self.current_x < self.target_x:
                self.current_x += self.speed

                if self.current_x >= self.target_x:
                    self.current_x = self.target_x
                    self.moving = False

            elif self.current_x > self.target_x:
                self.current_x -= self.speed

                if self.current_x <= self.target_x:
                    self.current_x = self.target_x
                    self.moving = False

            self.update_passenger_positions()

    def has_soldier(self):

        for passenger in self.passengers:
            if passenger.name == "Soldier":
                return True

        return False

    def unload_passenger(self):

        if len(self.passengers) == 0:
            return

        passenger = self.passengers.pop(0)

        if self.side == "right":

            passenger.side = "right"

            if passenger.name == "Soldier":
                passenger.move_to(620, 180)

            elif passenger.name == "Doctor":
                passenger.move_to(620, 280)

            elif passenger.name == "Civilian":
                passenger.move_to(690, 350)

            elif passenger.name == "Zombie":
                passenger.move_to(740, 180)

            elif passenger.name == "Food Supply":
                passenger.move_to(740, 280)

            elif passenger.name == "Medicine Kit":
                passenger.move_to(770, 380)

        else:

            passenger.side = "left"

            if passenger.name == "Soldier":
                passenger.move_to(60, 420)

            elif passenger.name == "Doctor":
                passenger.move_to(100, 280)

            elif passenger.name == "Civilian":
                passenger.move_to(80, 290)

            elif passenger.name == "Zombie":
                passenger.move_to(10, 290)

            elif passenger.name == "Food Supply":
                passenger.move_to(30, 210)

            elif passenger.name == "Medicine Kit":
                passenger.move_to(145, 260)

        self.update_passenger_positions()
    
    def move(self):

        if self.moving:
            return

        if self.side == "left":
            self.target_x = self.right_x
            self.side = "right"
        else:
            self.target_x = self.left_x
            self.side = "left"

        self.moving = True