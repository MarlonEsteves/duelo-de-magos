# cabeça própria do computador: pesos por mago (X.ia). Sem X.ia vale IA0, que é o jeito antigo
S='/tmp/claude-0/s/806285010649/scratchpad/';P='/home/user/duelo/regras.js';r=open(P).read()
import json,os
def s(a,b,n=1):
    global r
    assert r.count(a)==n,(r.count(a),a[:110]);r=r.replace(a,b)
fort=open(S+'ia_dificil.json').read().strip() if os.path.exists(S+'ia_dificil.json') else 'null'
s("const Magos={","const Magos={IA0:{at:1,foc:0,lc:12,pc:1.5,sob:1,dw:.75,dab:2,pec:2.4,pn:.9,up:2.2,cur:.21,esc:.21,ref:.32,pri:1.4,sel:.6,lim:.85,lr:.6,min:3.6,rs:25,ra:12,cm:2,cv:2,sv:20,xp:5,fe:.9,mon:0,md:0,ler:0,caj:null,cam:null},\n // pesos do rival difícil, achados jogando milhares de partidas\n IAD:"+fort+",\n w(X){return X.ia||this.IA0},\n ")
s(" valor(X,O,c,rod){if(c.mina)return{v:Math.max(0,(7-rod)*c.mina/3.6)"," valor(X,O,c,rod){const w=this.w(X);if(c.mina)return{v:Math.max(0,(7-rod)*c.mina/w.min)")
s("(X.pesc%2?.6:.4)","(X.pesc%2?w.sel:w.sel*.67)")
s("X.pecas<this.PECAS?2.2:.2)","X.pecas<this.PECAS?w.up:.2)")
s(":2.4+X.pecas*.9)",":w.pec+X.pecas*w.pn)")
s("c.cura)*.21*","c.cura)*w.cur*");s("Math.min(6,am*.21)","Math.min(6,am*w.esc)");s("Math.min(8,am*.32)","Math.min(8,am*w.ref)");s("Math.min(5,1.4+O.","Math.min(5,w.pri+O.")
s("const sobe=[.3,1.6,2.2,3,0][X.nv[e]]/","const mo=X.mon==null?0:(e===(X.mon+3)%4?w.mon*p*.1:0),sobe=w.sob*[.3,1.6,2.2,3,0][X.nv[e]]/")
s("a=p+sobe+(X.atk[e]>12?-1.5:0)","a=w.at*p+sobe+mo+w.foc*X.atk[e]*.1-(X.atk[e]>w.lc?w.pc:0)")
s("X.def[e]?.8:2:0)+this.DW*Math.min","X.def[e]?w.dab*.4:w.dab:0)+(X.mon===e?w.md:0)+w.dw*Math.min")
s("(X.ouro>=40?.6:prox>c.v&&X.ouro-c.v+X.renda<prox?1.15:.85)","(X.ouro>=40?this.w(X).lr:prox>c.v&&X.ouro-c.v+X.renda<prox?this.w(X).lim+.3:this.w(X).lim)")
s("res=X.arma?25:12;","res=X.arma?this.w(X).rs:this.w(X).ra;")
s("X.vida<20||(!this.temMonstro(rod+1)&&nc>1)))s=h;","X.vida<this.w(X).sv||(!this.temMonstro(rod+1)&&nc>1)))s=h;")
s("this.pior(vals[ord[0]],X,O)*2&&vals[ord[0]]-this.bonus(rod)<=2","this.pior(vals[ord[0]],X,O)*this.w(X).cv&&vals[ord[0]]-this.bonus(rod)<=this.w(X).cm")
s("-X.xp))*5-c*(X.vida<25?1.8:.9)","-X.xp))*this.w(X).xp-c*(X.vida<25?1.8:this.w(X).fe)")
s("rnd=Math.random){if(X.arma||X.pecas<this.PECAS)return false;","rnd=Math.random){if(X.arma||X.pecas<this.PECAS)return false;const q=this.w(X).caj;if(q){const V=this.visto(O),d=V.def.reduce((a,b)=>a+b,0),z={...q,perfurante:q.perfurante+d*.12,cacador:X.level<4?q.cacador:-9},k=Object.keys(z).sort((a,b)=>z[b]-z[a])[0];return this.monta(X,k)}")
s("k=Object.keys(w);let t=","k=Object.keys(w),q=this.w(X).cam;if(q)for(const x of k)w[x]=w[x]>0?Math.exp(q[x]*2):0;let t=")
# leitura do outro: se ele repete padrões, mistura a melhor resposta ao hábito com o jogo equilibrado
s("const W0=this.palpite(A,B),","const ler=this.w(A).ler,hb=ler&&hist.length>3?(()=>{const c=[.6,.6,.6,.6];hist.slice(-15).forEach((e,i,l)=>c[e]+=.5+.5*(i+1)/l.length);const s=c.reduce((a,b)=>a+b);return c.map(x=>x/s)})():null;const W0=this.palpite(A,B),")
i=r.index("L[x]+=D[x][q];i=L.indexOf(Math.max(...L))}");print(r[i:i+400])
open(S+'pre_ia.txt','w').write(r[i:i+700])
exec(open(S+'ia_fim.py').read()) if os.path.exists(S+'ia_fim.py') else None
open(P,'w').write(r);open(S+'regf.js','w').write(r.replace("T=500","T=150"))
