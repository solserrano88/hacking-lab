import socket
import struct 


# AF_INET = familia IPv4
# SOCK_RAW = socket crudo, recibe paquetes a nivel red sin filtrar
# IPPROTO_TCP  = nos quedamos solo con TCP (filtra UDP, ICMP, etc.)

s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)

print("Sniffer escuchando. Ctrl+C para detener.\n")

while True:
    raw_data, _ = s.recvfrom(65535)

    # Desempaquetar los primeros 20 bytes según el formato de la cabecera IP
    ip_header = struct.unpack('!BBHHHBBH4s4s', raw_data[:20])

    version_ihl = ip_header[0]
    ihl = (version_ihl & 0x0F) * 4    #Longitud real de la cabecera IP
    ttl         = ip_header[5]
    protocol    = ip_header[6]
    src_ip      = socket.inet_ntoa(ip_header[8])  # 4 bytes → "x.x.x.x"
    dst_ip      = socket.inet_ntoa(ip_header[9])

# --- Cabecera TCP (comienza después de la IP) ---
    tcp_header = struct.unpack('!HHLLBBHHH', raw_data[ihl:ihl + 20])
    src_port = tcp_header[0]
    dst_port = tcp_header[1]
    flags    = tcp_header[5]

    # --- Decodificar flags ---
    syn = (flags & 0x02) >> 1
    ack = (flags & 0x10) >> 4
    rst = (flags & 0x04) >> 2
    fin =  flags & 0x01
    psh = (flags & 0x08) >> 3

    # Construir string legible
    flag_str = ""
    if syn: flag_str += "SYN "
    if ack: flag_str += "ACK "
    if rst: flag_str += "RST "
    if fin: flag_str += "FIN "
    if psh: flag_str += "PSH "

    print(f"{src_ip}:{src_port}  ->  {dst_ip}:{dst_port}   [{flag_str.strip()}]")