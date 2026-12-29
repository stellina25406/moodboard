# Φτιάχνει το moodboard.html από τα κομμάτια του: python3 build.py
import json
from places_en import EN
from areas_en import AREN, MEEN
h = open('base.html', encoding='utf8').read()
j = '{\n' + open('app_data.js', encoding='utf8').read() + open('app_main.js', encoding='utf8').read() + '}\n'
P = json.load(open('places.json', encoding='utf8'))
d = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
j = j.replace('__PLACES__', d(P)).replace('__PEN__', d(EN)).replace('__AREN__', d(AREN)).replace('__MEEN__', d(MEEN))
open('moodboard.html', 'w', encoding='utf8').write(h.replace('__APP__', j))
print(len(P), 'μέρη')
