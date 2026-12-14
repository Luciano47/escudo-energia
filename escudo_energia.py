"""Escudo Energia - defesa sistema elétrico contra hackers humanos e IA (simulado/educacional, defensivo)"""
import re, time, hashlib
class EscudoEnergia:
    def __init__(self): self.bloqueados=set(); self.tentativas={}; self.log=[]
    def analisar(self, ip, comando, origem="humano"):
        c=comando.lower()
        perigos=["desligar rede","apagar sistema","injetar","bypass","scada off","breaker open","desarmar proteção","rm -rf","drop table","shutdown grid"]
        if ip in self.bloqueados: return "BLOQUEADO"
        score=sum(30 for p in perigos if p in c)
        if origem=="ia" and score>0: score+=20
        self.tentativas[ip]=self.tentativas.get(ip,0)+(1 if score else 0)
        if score>=30 or self.tentativas[ip]>=3:
            self.bloqueados.add(ip); self.log.append((ip,comando,origem,time.time())); return "BLOQUEADO E ALERTA"
        return "PERMITIDO" if score==0 else "SUSPEITO"
    def integridade(self, dados): return hashlib.sha256(dados.encode()).hexdigest()
if __name__=="__main__":
    e=EscudoEnergia(); print(e.analisar("1.1.1.1","desligar rede","ia"))
# Integração Escudo Anti-Hacker
try:
    from escudo import Escudo as EscudoAntiHacker
except ImportError:
    EscudoAntiHacker=None
