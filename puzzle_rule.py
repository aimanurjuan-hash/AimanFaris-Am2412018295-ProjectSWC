class Puzzle_rule:

    def __init__(self, characters):
        self.characters = characters

    def get_characters_on_side(self, side):

        names = []

        for character in self.characters:
            if character.side == side:
                names.append(character.name)

        return names

    def check_rules(self):

        left_side = self.get_characters_on_side("left")
        right_side = self.get_characters_on_side("right")

        result = self.check_side(left_side)

        if result is not None:
            return result

        result = self.check_side(right_side)

        if result is not None:
            return result

        return None

    def check_side(self, side_characters):

        has_zombie = "Zombie" in side_characters
        has_civilian = "Civilian" in side_characters
        has_soldier = "Soldier" in side_characters
        has_doctor = "Doctor" in side_characters

        # Zombie cannot be left with Civilian
        # unless Soldier or Doctor is there
        if has_zombie and has_civilian and not has_soldier and not has_doctor:
            return "The Zombie has infected the Civilian!"

        return None