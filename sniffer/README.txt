# Raw TCP Sniffer

Sniffer didáctico en Python que captura tráfico TCP con raw sockets,
parsea cabeceras IP y TCP, y decodifica flags TCP mediante bit-masking.

## Uso

```bash
sudo python3 sniffer.py
```

## Output de ejemplo

45.33.32.156:22  ->  192.168.100.168:35531   [SYN ACK]
45.33.32.156:443 ->  192.168.100.168:35531   [ACK RST]


## Conceptos aplicados

- Raw sockets (AF_INET / SOCK_RAW / IPPROTO_TCP)
- Parseo de cabeceras IPv4 y TCP con `struct.unpack`
- Decodificación de flags TCP (SYN, ACK, RST, FIN, PSH) por bit-masking
- Verificación empírica de SYN scan comparando captura vs. output de Nmap

## Limitaciones

- En Linux con IPPROTO_TCP solo se capturan paquetes entrantes a nivel IP.
- Para captura bidireccional, ver `AF_PACKET` o `scapy`.

## Plataforma

Probado en Kali Linux 2024.4.
