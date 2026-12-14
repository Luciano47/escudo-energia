import re,time,hashlib
class Escudo:
    def __init__(self): self.bloqueados=set(); self.tent={}
    def analisar(self,ip,texto):
        t=texto.lower(); perigos=["sql injection","' or 1=1","<script","brute force","senha errada","port scan","nmap","exploit","malware","ransomware","phishing"]
        if ip in self.bloqueados: return "BLOQUEADO"
        s=sum(25 for p in perigos if p in t)
        self.tent[ip]=self.tent.get(ip,0)+(1 if s else 0)
        if s>=25 or self.tent[ip]>=3: self.bloqueados.add(ip); return "BLOQUEADO E ALERTA"
        return "PERMITIDO"
if __name__=="__main__": print(Escudo().analisar("1.1.1.1","nmap port scan"))
