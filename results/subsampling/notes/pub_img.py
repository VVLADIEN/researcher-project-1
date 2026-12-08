import json
from step import *
R='C:/ClaudeProjects/researcher-project-1/results/subsampling/plots'
t=read()
if '### 5.1 Результаты\n\n_(после прогона)_' in t: write(t.replace('### 5.1 Результаты\n\n_(после прогона)_','### 5.1 Результаты\n',1))
done('Подогнать схему по 200 случайным подвыборкам из 30')
L=[('exp1/spread.png','График 1. Разброс параметров по 200 подвыборкам из 20 частот и по шести окнам частот','### 4.1 Результаты'),
('exp1/corr.png','График 2. Корреляции параметров, 200 подвыборок из 20 частот','### 4.1 Результаты'),
('exp1/pairs.png','График 3. Пары α и Q, R_a и C_A, 200 подвыборок из 20 частот','### 4.1 Результаты'),
('spread.png','График 4. Разброс параметров по подвыборкам из 20 и 30 частот (без множителя 1,73) и по шести окнам','### 5.1 Результаты'),
('corr.png','График 5. Корреляции параметров в обоих экспериментах','### 5.1 Результаты')]
out=[]
for f,c,s in L:
    r=call('publish_image',board_id=B,card_id=C,source_path=R+'/'+f,caption=c,section=s); print(f,r.get('markdown_path')); out.append((c,r.get('markdown_path')))
json.dump(out,open('images.json','w',encoding='utf8'),ensure_ascii=False)
note('Выполнено: оба эксперимента, графики опубликованы. Сейчас: таблицы и выводы. Блокеры: нет.')
t=read(); print(t[:900]); i=t.index('## 4. Экс'); print(t[i:])
