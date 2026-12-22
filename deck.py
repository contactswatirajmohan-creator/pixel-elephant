import random


class Deck:
    """A shuffled pile of cards. Nothing repeats until the pile runs out."""

    def __init__(self, cards):
        self.cards = list(cards)
        self.pile = []
        self.last = None

    def draw(self):
        if not self.pile:
            self.pile = random.sample(self.cards, len(self.cards))
            if self.pile[-1] == self.last and len(self.pile) > 1:
                self.pile.reverse()  # don't start the new pile with the last card
        self.last = self.pile.pop()
        return self.last
