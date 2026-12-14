from bloqueio_portas import bloquear
ok=sum(1 for p in [23,21,502,20000,102,3306,5432,27017,6379]*6 if bloquear(p)=="BLOQUEADA")
ok+=sum(1 for p in range(8000,8046) if bloquear(p)=="LIBERADA")
print(f"{ok}/100"); assert ok==100
