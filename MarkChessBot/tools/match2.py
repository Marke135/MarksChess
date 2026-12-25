import chess,random,sys,time,subprocess
from multiprocessing import Pool
import chess,subprocess,random,time
def eng(w): return subprocess.Popen(['node','eng.js',w],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def ask(p,ms,f): p.stdin.write(f'go|{ms}|{f}\n');p.stdin.flush();return p.stdout.readline().split()
def pair(seed):
    r=random.Random(seed);op=chess.Board()
    for _ in range(6): op.push(r.choice(list(op.legal_moves)))
    new,old=eng('core.wasm'),eng('old/core.wasm');res=[]
    for side in (True,False):
        b=op.copy();fens=[b.fen()]
        for p in (new,old): p.stdin.write('new|0|\n')
        while not b.is_game_over(claim_draw=True):
            b.push_uci(ask(new if b.turn==side else old,50,';'.join(fens[-100:]))[0]);fens.append(b.fen())
        o=b.outcome(claim_draw=True).winner
        res.append(1 if o is None else 0 if o==side else 2)
    new.kill();old.kill();return res
if __name__=='__main__':
    a,n=int(sys.argv[1]),int(sys.argv[2]);t=time.time()
    with Pool(2) as p, open('res.txt','a') as f:
        for res in p.imap_unordered(pair,range(a,a+n)):
            f.write(''.join('%d\n'%x for x in res));f.flush()
            if time.time()-t>270: break
    l=open('res.txt').read().split();print(len(l),'W D L',[l.count(c) for c in '012'])
