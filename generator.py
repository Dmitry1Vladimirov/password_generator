import os
from random import randrange

class Generator:
    def __init__(self):
        self._LEN_WORD = 5
        self.words = self._set_words()

    def gen_pass(self):
        self.print_with_input("Добро пожаловать в генератор паролей!")
        while True:
            try:
                count_of_words = int(self.print_with_input(_inp = "Введи из скольки слов должен состоять твой пароль: ", return_value=True))
                words = self._list_of_random_words(count_of_words)
                self.print_with_input(_str = f"Твой пароль: {' '.join(words)}")
                choice = self.print_with_input(_inp="Хочешь сгенерировать ещё один пароль?(Y/N)", return_value=True)

                if choice.upper() != "Y":
                    self._clear_console()
                    self.print_with_input("Всего доброго!")
                    return None

            except ValueError:
                self.print_with_input(_str = "Необходимо ввести целое число!")

            self._clear_console()


    def _list_of_random_words(self, count):
        res = set()
        while len(res) != count:
            res.add(self.words[self._rand_numbers()])
        return res

    def _rand_numbers(self):
        return int("".join([str(randrange(1, 7)) for _ in range(self._LEN_WORD)]))

    @staticmethod
    def _set_words():
        res = {}
        with open("words.txt", 'r') as f:
            for i in f:
                item, value = i.split()
                res[int(item)] = value
        return res

    @staticmethod
    def print_with_input(_str="", *, _inp="", return_value=False):
        if _str:
            print(_str)
        if _inp:
            value = input(_inp)
        print("-" * 47)
        if return_value:
            return value
        return None

    @staticmethod
    def _clear_console():
        os.system('cls' if os.name == 'nt' else 'clear')


if __name__ == "__main__":
    gen = Generator()
    gen.gen_pass()





