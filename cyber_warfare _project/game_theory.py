class GameTheoryModel:

    def __init__(self):

        self.w1 = 5
        self.w2 = 10

        self.Ca1 = 2
        self.Ca2 = 4

        self.Cd1 = 2
        self.Cd2 = 4

    def payoff(self, attack, defend):

        if attack == 0 and defend == 0:
            return (0,0)

        if attack == 1 and defend == 0:
            return (self.w1 - self.Ca1, self.Ca1 - self.w1)

        if attack == 2 and defend == 0:
            return (self.w2 - self.Ca2, self.Ca2 - self.w2)

        if attack == 1 and defend == 1:
            return (self.Cd1 - self.Ca1, self.Ca1 - self.Cd1)

        if attack == 2 and defend == 1:
            return (self.w2 + self.Cd1 - self.Ca2, self.Ca2 - self.w2 - self.Cd1)

        if defend == 2:
            return (self.Cd2 - self.Ca2, self.Ca2 - self.Cd2)

        return (0,0)


def compute_nash():

    w1 = 5
    w2 = 10
    Ca1 = 2
    Ca2 = 4
    Cd1 = 2
    Cd2 = 4

    Pa0 = Ca1 / w1
    Pa1 = Ca2 / w2 - Ca1 / w1
    Pa2 = 1 - Ca2 / w2

    Pd0 = 1 - ((Cd2 - Cd1)/w2 + Cd1/w1)
    Pd1 = Cd1 / w1
    Pd2 = (Cd2 - Cd1) / w2

    return [Pa0,Pa1,Pa2], [Pd0,Pd1,Pd2]