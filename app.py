
import csv
import random
import asyncio
import itertools

from nicegui import ui



LIMIT = 206



with open('data.csv', newline='', encoding='utf-8') as f:
    data = {
        row['id']: {
            'keyword': row['keyword'],
            'kanji': row['kanji']
        }
        for row in itertools.islice(csv.DictReader(f), LIMIT)
    }

current_id = random.choice(list(data.keys()))
ui.dark_mode().enable()
with ui.card().classes('w-96 text-sm'):
    with ui.row().classes('items-center gap-30'):

        async def submit():
            if answer.value == data[current_id]['kanji']:
                result.set_text('Correct!')
                await asyncio.sleep(0.2)
                next_record()
            else:
                result.set_text(f"Incorrect: {data[current_id]['kanji']}")

        
        async def next_record():
            global current_id
            current_id = random.choice(list(data.keys()))
            record.set_text(f"{data[current_id]['keyword']}")
            answer.set_value('')
            result.set_text('')
            

        record = ui.label(f"{data[current_id]['keyword']}")
        next_button = ui.button('Next', on_click=next_record)


    with ui.row().classes('iitems-center flex-nowrap w-full'):
        answer = ui.input('')
        next_button.on('click', js_handler=f'''
            () => {{
                const el = getElement({answer.id}).$refs.qRef.getNativeElement();
                el.focus();
            }}
        ''')

        submit_button = ui.button('submit', on_click=submit)
        result = ui.label()


ui.run()