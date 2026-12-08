import pathlib
from datetime import datetime
from adapter import call
B="board-method-subsampling"; C=pathlib.Path(__file__).with_name('card_id.txt').read_text().strip()
def read():
    r=call('read_report',board_id=B,card_id=C); return r['content'] if isinstance(r,dict) else r
def write(t): return call('write_report',board_id=B,card_id=C,content=t)
def note(s):
    t=read().split('\n'); s='live_note: Проверено '+datetime.now().astimezone().strftime('%d.%m.%Y %H:%M %z')+'. '+s
    i=[k for k,l in enumerate(t) if l.startswith('live_note:')]
    if i: t[i[0]]=s
    else: t.insert(2,s+'\n')
    write('\n'.join(t))
def done(starts):
    for l in read().split('\n'):
        if l.startswith('- [ ] '+starts): return call('complete_subtask',board_id=B,card_id=C,task=l[6:]) and print('OK',starts)
    raise SystemExit('не найдено: '+starts)
