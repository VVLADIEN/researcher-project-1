import pathlib
import adapter
adapter.RUN="run-f84dc86fe7a0465fa80e6f25ebfdf1d5"
import step
call=adapter.call; B=step.B; C=step.C; P=pathlib.Path
t=step.read()
for a,b in [
("Q, α и R_a к выбору точек устойчивы, но не проходят по окнам.","Q, α и R_a проходят порог по подвыборкам из 20 частот, но не проходят по окнам."),
("U для C_eff равна 2,4 % против 8,8 % для Q.","U для C_eff равна 2,4 % против 8,8 % для Q; по 30 частотам с множителем 3,0 % против 10,9 %."),
("Этот столбец добавлен после прогонов и в правило вывода не входит.","Этот столбец рассчитан по `results/free/metrics.json`, добавлен после прогонов и в правило вывода не входит."),
("Статус: в работе  ","Статус: завершено  ")]:
    assert t.count(a)==1,a
    t=t.replace(a,b)
step.write(t)
for l in [l for l in step.read().split('\n') if l.startswith('- [ ] ')]:
    call('complete_subtask',board_id=B,card_id=C,task=l[6:])
step.note('Выполнено: оба эксперимента, таблицы, графики и выводы, ревью пройдено. Блокеры: нет.')
call('update_node',node_id='method-subsampling',description=P('node_desc_final.md').read_text(encoding='utf8'))
call('update_card',board_id=B,card_id=C,column_id='done')
c=P('conclusion.md').read_text(encoding='utf8').replace("так же связаны последовательное сопротивление и ёмкость анода.","последовательное сопротивление и ёмкость анода тоже компенсируют друг друга.")
P('conclusion.md').write_text(c,encoding='utf8')
q,n=[l.split(': ',1)[1] for l in c.strip().split('\n')]
ans=("U по 20 частотам / U по 30 частотам с множителем 1,73 / W по 6 окнам: R_c 2,3 / 3,2 / 5,5 % (надёжно); R_ct 7,1 / 7,0 / 6,4 % (надёжно, в окне 150–540 Гц −12,8 %); "
"Q 8,8 / 10,9 / 48,1 %, α 0,014 / 0,018 / 0,065, R_a 8,1 / 9,9 / 20,1 %, C_A 47,6 / 61,4 / 136,3 % (не надёжно). Порог 10 %, для α 0,03. "
"r: α–ln Q −0,992 и −0,995; ln R_a–ln C_A 0,989 и 0,989. C_eff: U 2,4 %, W 10,1 %. По 200 подвыборок каждого размера.")
print(str(call('conclusion',board_id=B,card_id=C,conclusion=dict(question=q,narrative=n,answer=ans,certainty='tentative',importance=5)))[:300])
v=call('view')
print([(x['id'],x['column_id']) for b in v['boards'] if b['id']==B for x in b['cards']])
m=[x for x in v['nodes'] if x['id']=='method-subsampling'][0]
print(m['research_questions'], m['description'][-150:])
r=step.read(); print('open',r.count('- [ ]'),'done',r.count('- [x]')); print(r[:600])
