import random


class Deck:
    """A shuffled pile of cards. Nothing repeats until the pile runs out."""

    def __init__(self, cards, already_seen=()):
        self.cards = list(cards)
        self.seen = [card for card in self.cards if name_of(card) in already_seen]
        self.pile = [card for card in self.cards if card not in self.seen]
        random.shuffle(self.pile)
        self.last = None

    def draw(self):
        if not self.pile:
            self.seen = []
            self.pile = random.sample(self.cards, len(self.cards))
            if self.pile[-1] == self.last and len(self.pile) > 1:
                self.pile.reverse()  # don't start the new pile with the last card
        self.last = self.pile.pop()
        self.seen.append(self.last)
        return self.last

    def names_seen(self):
        return [name_of(card) for card in self.seen]


def name_of(card):
    """Facts and books are known by their trail. Plain lines are just themselves."""
    return card["look up"] if isinstance(card, dict) else card
