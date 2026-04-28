class Generator:
    def __init__(self):
        self.words = self._set_words()

    @staticmethod
    def _set_words():
        res = {}
        with open("words.txt", 'r') as f:
            for i in f:
                item, value = i.split()
                res[int(item)] = value
        return res


if __name__ == "__main__":
    gen = Generator()





