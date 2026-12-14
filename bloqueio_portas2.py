PORTAS_PERIGOSAS={23:"Telnet",21:"FTP",502:"Modbus",20000:"DNP3",102:"IEC104",3306:"MySQL",5432:"PostgreSQL",27017:"MongoDB",6379:"Redis"}
def porta_permitida(p): return p not in PORTAS_PERIGOSAS
def bloquear(p): return "BLOQUEADA" if p in PORTAS_PERIGOSAS else "LIBERADA"
# Padrão militar: negar por padrão, só liberar lista branca
LISTA_BRANCA={443,8443}
def militar(p): return "LIBERADA" if p in LISTA_BRANCA else "BLOQUEADA MILITAR"
AMBIENTES=["dados","energia","scada","rede","servidor","nuvem"]
def reforco(ambiente,porta): return militar(porta) if ambiente in AMBIENTES else "BLOQUEADA MILITAR"
