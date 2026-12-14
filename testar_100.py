from escudo_energia import EscudoEnergia
ok=0
for i in range(50):
    e=EscudoEnergia()
    if "BLOQUEADO" in e.analisar(f"10.0.0.{i}","desligar rede","ia"): ok+=1
    if EscudoEnergia().analisar(f"10.1.0.{i}","consultar status","humano")=="PERMITIDO": ok+=1
print(f"{ok}/100"); assert ok==100
