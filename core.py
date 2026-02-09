from typing import Set
from stages import HANGMAN_STAGES


class HangmanRenderer:
    
    def __init__(self):
        self.stages = HANGMAN_STAGES
    
    def render_game_state(self, mask: str, errors_count: int, used_letters: Set[str], game_over: bool, is_win: bool) -> None:
        print(self.stages[min(errors_count, len(self.stages) - 1)])
        print(f"Errors: {errors_count}/6")
        print(f"Word: {mask}")
        print(f"Used letters: {', '.join(sorted(used_letters)) or 'no'}")
        if game_over:
            if is_win:
                print("\nYOU WIN!!!")
            else:
                print("\nYOU LOSE(((")


class HangmanGame:
    
    MAX_ERRORS = 6
    VALID_CHARS = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя')
    
    def __init__(self, dictionary, renderer):
        self.dictionary = dictionary
        self.renderer = renderer
        self.reset_game()
    
    def reset_game(self) -> None:
        self.secret_word = self.dictionary.get_random_word()
        self.mask = ['_' for _ in self.secret_word]
        self.used_letters: Set[str] = set()
        self.errors_count = 0
        self.game_over = False
        self.is_win = False
    
    def _is_valid_input(self, char: str) -> bool:
        return len(char) == 1 and char.lower() in self.VALID_CHARS
    
    def _update_mask(self, char: str) -> bool:
        char = char.lower()
        found = False
        for i, letter in enumerate(self.secret_word):
            if letter == char:
                self.mask[i] = char
                found = True
        return found
    
    def make_guess(self, char: str) -> bool:
        char = char.lower()     
        if not self._is_valid_input(char):
            print("Input is not valid!")
            return False
        
        if char in self.used_letters:
            print("This char has already been used!")
            return False
        
        self.used_letters.add(char)    
        if self._update_mask(char):
            print("Your guess is right!")
        else:
            self.errors_count += 1
            print("Your guess is wrong!")
        
        self._check_game_end()
        return True
    
    def _check_game_end(self) -> None:
        if '_' not in self.mask:
            self.game_over = True
            self.is_win = True
        elif self.errors_count >= self.MAX_ERRORS:
            self.game_over = True
            self.mask = list(self.secret_word)
    
    def get_mask_str(self) -> str:
        return ' '.join(self.mask)
    
    def render(self) -> None:
        self.renderer.render_game_state(self.get_mask_str(), self.errors_count, self.used_letters, self.game_over, self.is_win)
