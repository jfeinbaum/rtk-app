
import csv
import random
import itertools
import logging

from nicegui import ui

logging.getLogger('nicegui').setLevel(logging.ERROR)


START_ID, END_ID = 1, 249

class Game:
    def __init__(self):

        with open('data.csv', newline='', encoding='utf-8') as f:
            self.data = {
                row['id']: {
                    'keyword': row['keyword'],
                    'kanji': row['kanji']
                }
                for row in itertools.islice(csv.DictReader(f), START_ID - 1, END_ID)
            }

        self.total = len(self.data)

        self.next_kanji()


    def is_correct_answer(self, input_kanji):
        return input_kanji == self.data[self.current_id]['kanji']

    def remove_current(self):
        self.data.pop(self.current_id)

    def next_kanji(self):
        self.current_id = random.choice(list(self.data.keys()))
        self.current_keyword = self.data[self.current_id]['keyword']
        self.current_kanji = self.data[self.current_id]['kanji']

        
class GUI:
    def __init__(self):
        self.game = Game()
        self.create_ui()

    def create_ui(self):

        ui.dark_mode().enable()

        with ui.card().classes('w-96 text-sm'):

            with ui.row().classes('items-center gap-30'):

            
                self.keyword_label = ui.label(f"{self.game.current_keyword}").classes('w-12 shrink-0 text-2xl')
                self.next_button = ui.button('Next', on_click=self.next_clicked)
                


            with ui.row().classes('items-center gap-3'):
                
                self.kanji_input = ui.input('').classes('w-36 shrink-0 text-3xl')
                self.submit_button = ui.button('submit', on_click=self.submit_clicked)
                self.result_label = ui.label().classes('text-2xl')
            self.score_label = ui.label(f'(0/{self.game.total})')

    def next_clicked(self):
        self.game.next_kanji()
        self.submit_button.enable()
        self.keyword_label.set_text(self.game.current_keyword)
        self.kanji_input.set_value('')
        self.result_label.set_text('')
        self.next_button.on('click', js_handler=f'''
                () => {{
                    const el = getElement({self.kanji_input.id}).$refs.qRef.getNativeElement();
                    el.focus();
                }}
            ''')

    def submit_clicked(self):
        guess = self.kanji_input.value
        if guess:
            if self.game.is_correct_answer(guess):
                self.result_label.set_text('Correct!')
                self.game.remove_current()
                self.submit_button.disable()
                self.score_label.set_text(f'({self.game.total - len(self.game.data)}/{self.game.total})')

            else:
                self.result_label.set_text(f'{self.game.current_kanji}')


@ui.page('/')
def home():
    GUI()


ui.run(title='RTK Practice', favicon='character.png')