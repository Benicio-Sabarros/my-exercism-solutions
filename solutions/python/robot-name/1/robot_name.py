import random

class Robot:
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    robot_names = set()
    def __init__(self):
        self.name = self._generate_name()

    def reset(self):
        old_name = self.name
        self.name = self._generate_name()
        Robot.robot_names.remove(old_name)

    def _generate_name(self):
        if len(Robot.robot_names) == 26 * 26 * 1000:
            raise RuntimeError("No names remaining")
            
        while True:
            name = (
                random.choice(Robot.alphabet)
                + random.choice(Robot.alphabet)
                + f"{random.randint(0, 999):03}"
            )

            if name not in Robot.robot_names:
                Robot.robot_names.add(name)
                return name