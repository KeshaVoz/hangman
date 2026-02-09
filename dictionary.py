import os
import random
from typing import List


class HangmanDictionary:
    VALID_CHARS = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя')
    
    def __init__(self, words_file: str = 'words.txt'):
        self.words_file = words_file
        self.words: List[str] = []
        self._load_words()
    
    def _load_words(self) -> None:
        if not os.path.exists(self.words_file):
            self._create_default_words()
            return
        
        try:
            with open(self.words_file, 'r', encoding='utf-8') as f:
                raw_words = f.readlines()
                self.words = [word.strip().lower() for word in raw_words if 4 <= len(word.strip()) <= 15 and word.strip().isalpha()]
        except Exception as e:
            print(f"Reading error: {e}")
            self._create_default_words()
    
    def _create_default_words(self) -> None:
        default_words = ['аббатство', 'абонент']
        self.words = default_words
        with open(self.words_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(default_words) + '\n')
    
    def get_random_word(self) -> str:
        if not self.words:
            raise ValueError("Dictionary is empty")
        return random.choice(self.words)
