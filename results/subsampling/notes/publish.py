import json, pathlib
from adapter import call
B="board-method-subsampling"; M="method-subsampling"
v=call('view'); n=[x for x in v['nodes'] if x['id']==M][0]
add=pathlib.Path('node_desc_add.md').read_text(encoding='utf8').strip()
if 'Гипотезы автоисследования' not in n['description']:
    call('update_node',node_id=M,description=n['description'].rstrip()+"\n\n"+add)
print(str(call('phase',phase='hypotheses',node_ids=[M]))[:400])
title,desc=pathlib.Path('card.txt').read_text(encoding='utf8').strip().split('\n')
print(str(call('create_card',board_id=B,title=title,description=desc))[:600])
v=call('view'); c=[b for b in v['boards'] if b['id']==B][0]['cards']; print([(x['id'],x['title'],x['column_id']) for x in c])
cid=[x['id'] for x in c if x['title']==title][0]
pathlib.Path('card_id.txt').write_text(cid)
rep=pathlib.Path('report_setup.md').read_text(encoding='utf8').replace('CARD_ID',cid)
print(str(call('write_report',board_id=B,card_id=cid,content=rep))[:400])
print(str(call('phase',phase='backlog',cards=[dict(board_id=B,card_id=cid)]))[:400])
d=[x for x in call('view')['nodes'] if x['id']==M][0]; print(d['title'], len(d['description']), d['description'][-200:])
