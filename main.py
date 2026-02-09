from dictionary import HangmanDictionary
from core import HangmanRenderer, HangmanGame


class HangmanManager:  
    def __init__(self):
        self.dictionary = HangmanDictionary()
        self.renderer = HangmanRenderer()
        self.game = HangmanGame(self.dictionary, self.renderer)
    
    def _get_player_input(self, prompt: str = "Your turn: ") -> str:
        while True:
            try:
                return input(prompt).lower().strip()
            except KeyboardInterrupt:
                print("\nBye")
                raise SystemExit
    
    def _show_main_menu(self) -> int:
        print("\n" + "*" * 30)
        print("HANGMAN GAME")
        print("*" * 30)
        print("1. New game")
        print("0. Exit")
        print("*" * 30)
        
        choice = self._get_player_input("Choose action: ")
        return 1 if choice == '1' else 0
    
    def _play_round(self) -> None:
        self.game.reset_game()        
        print(f"\n New word! Length: {len(self.game.secret_word)} letters")
        self.game.render()
                
        while not self.game.game_over:
            char = self._get_player_input("Your turn: ")
            if self.game.make_guess(char):
                self.game.render()
                print("*" * 40)
            else:
                print("Try again!\n")
    
    def run(self) -> None:
        print("Wrlcome to Hangman Game")
        
        while True:
            try:
                choice = self._show_main_menu()
                if choice == 0:
                    print("Bye")
                    break
                
                self._play_round()
                input("\nPress Enter to continue")
            except KeyboardInterrupt:
                print("\n\nGG!Bye!")
                break


def main():
    try:
        menu = HangmanManager()
        menu.run()
    except KeyboardInterrupt:
        print("\nBye")
    except Exception as e:
        print(f"Error {e}")


if __name__ == "__main__":
    main()
