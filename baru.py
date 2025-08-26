import socket
import requests
import os
import subprocess
import dns.resolver
import whois
from colorama import Fore, Style, init

init(autoreset=True)

# ASCII Art Banner
banner = f"""{Fore.RED}
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢟⣫⣽⣶⣶⣶⣆⠠⣉⣴⣾⣿⣿⣿⣷⣶⠈⠍⠙⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⣾⣿⣿⣿⣿⣿⣿⡌⠘⡿⠟⠻⢿⣿⣿⠿⠟⢸⣿⣿⡇⠁⢾⣿⣿⣿⣿⣿⡞⣿⣿⡿⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⣫⠛⠋⣠⣾⣿⣿⣿⢡⣻⡏⢣⠀⣷⡄⣴⣿⣿⢣⡆⠸⢸⣿⡿⠁⣰⣷⣦⡌⢿⣿⣿⣿⢸⣿⠇⠿⢿⠟⠋⣩⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢋⣥⣾⣿⣿⣷⣦⡹⣿⣿⣿⠘⡧⡇⠈⠀⡿⠟⠘⢛⣛⣘⡀⣘⣿⣟⣀⡀⠿⢿⢛⢅⡤⣿⣿⣿⡇⡿⠀⠀⠀⠠⢌⣒⣶⣖⡂⢩⣽⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⣴⣿⣿⣎⢿⣿⡿⢻⣧⠰⣾⣁⠀⣸⣷⡨⠐⠒⣒⡭⠅⡀⠙⠻⢶⣮⣝⡫⢙⢿⣶⡶⢦⣀⠉⢿⣿⡇⠁⠀⢀⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⠡⣾⣿⣿⣿⣿⣆⠹⣀⢘⡛⠃⠉⢀⠔⣩⡿⠁⢻⣶⣤⣵⣄⢦⢡⡠⢄⠙⢿⣿⣶⣅⠙⢷⣦⡙⠳⣄⠙⢁⡀⢀⣡⣤⣤⣤⡈⠙⠻⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣧⢻⣿⠿⣿⣿⣿⣦⠘⢈⠜⠁⠀⣠⣾⣿⠃⢠⣽⣏⢻⣿⣿⣧⡂⢿⣷⣄⠱⣽⣿⣿⣿⣆⠹⡹⣦⣀⠀⠀⠐⢎⣉⠛⢿⣿⣿⣷⡑⢻⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⢃⣿⡐⢮⡙⢛⣛⡃⠀⠀⠀⣰⣿⣿⠃⠀⣼⣟⣿⡇⢻⣿⣿⣷⡈⢿⣿⡛⣷⠹⣿⣿⣿⣧⡀⢻⢻⣷⣄⠀⠈⢻⣿⡆⡍⠉⠙⢿⣌⣿⣿⣿⣿⣿⣿⣿
⡙⣿⣿⣿⣿⣿⣿⡟⣡⡏⠀⠀⠀⢨⣂⠙⠑⢀⡄⢀⣿⣿⣿⠀⡄⣿⢸⣿⡟⡄⢹⣿⣿⣷⡘⣿⡇⢸⣇⠹⣿⣿⣿⣿⠀⣧⣹⣿⣷⣄⠀⠀⢤⡀⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿
⣿⣮⠻⣿⣿⣿⣟⠀⣿⣿⣶⣾⣿⡆⠿⠁⢠⡾⠁⣸⣿⣿⡇⢰⢿⣿⢸⣿⣿⢰⣠⣿⣿⣿⣧⣸⣷⠀⣇⠀⢹⣿⣿⢹⠀⢸⣧⠡⡹⣿⣷⠑⠌⢻⣾⣶⣄⠈⠹⣿⣿⣿⣿⣿⣿
⣿⣿⣷⣝⠻⣿⣿⣇⣿⣿⣿⡟⢋⣠⠀⢠⢟⡼⠃⣿⣿⣿⡇⢸⢸⣿⠈⣿⣿⡈⣿⡏⢻⣿⣿⡇⢿⠀⣿⠀⠈⣿⣿⡸⠀⠀⢻⣇⢱⠙⣿⣇⠈⢆⠉⢉⣛⡃⠠⠘⢿⣿⣿⣿⣿
⣄⠉⠙⠻⢦⡈⢻⣿⡘⠿⠋⠔⠛⠋⠀⢏⠞⣱⠀⣿⣿⣿⡇⢸⢸⡟⠀⣿⣿⡇⢹⣇⠀⢻⣿⣿⣸⠀⣿⠀⠀⢸⣿⡇⠀⠀⠘⣿⡎⠀⠛⣿⠀⠘⡆⠀⠙⠻⣿⣶⣤⣙⡻⣿⣿
⣭⣭⣄⡀⠀⠈⠀⠙⣿⣆⠀⠀⠠⠃⢰⠊⣼⠏⢠⣿⣿⣿⣇⠀⢸⡇⠀⣿⣿⡇⣿⣿⠀⢆⢻⣿⡇⠀⣿⠀⠀⢸⡿⠀⠾⠞⠂⠛⣣⣦⣆⢹⠀⠀⠸⣦⠀⢀⠀⠀⠀⣀⠀⣿⣿
⠭⠭⣛⣛⠻⠶⢤⡀⠈⠻⠀⠀⠀⠀⠈⠞⢡⡆⢰⣿⣿⣿⣿⡀⢺⣿⠀⣿⣿⡇⣿⣿⢠⠘⡌⣿⠇⣠⠿⣀⣵⢆⠏⠀⠀⠨⣭⣭⣑⡒⠀⠈⠁⠀⠂⢿⣇⠀⠀⠉⠂⠀⠁⣿⣿
⠿⠗⣒⣂⣤⣤⠄⠀⠀⠀⠀⠀⠀⡀⣀⣴⣿⡇⠈⣿⡿⣿⣿⡇⢸⣿⠀⣿⣿⢧⢹⡿⠼⢀⣁⣙⠺⢶⣿⣿⣿⡸⣤⡀⠠⢰⢸⣿⡿⠇⢶⠠⡀⠀⠀⢸⣿⠀⠀⠀⠀⠀⠀⠸⣿
⡶⢖⣒⣭⡥⠖⠋⠁⠀⠀⠷⠐⠀⠘⣿⣿⣿⣇⢀⢹⣿⠘⣿⣧⠘⣿⠀⣿⡿⠸⠈⠁⠉⣐⣤⣀⢐⣛⣿⣿⣿⣷⣬⣿⣶⣤⣭⡁⣄⣠⣴⡆⠃⠀⠀⢸⣿⠀⢀⠀⠀⠀⠀⠀⢹
⣶⡿⠿⠁⠀⠀⠀⠀⠀⠀⣁⠀⠠⡁⣦⣭⣭⣿⡘⡎⣿⣧⠘⣿⣇⠹⠀⣿⠀⠋⠀⠐⠛⢿⣿⡿⠃⣿⣿⣿⣿⢰⠖⣩⡏⢿⣿⣿⣿⣿⣿⣿⡆⠀⠀⢸⠏⢷⡰⣄⠀⠀⠀⠀⠘
⡇⠀⠀⠀⠀⠀⠀⡀⠀⡀⢻⡷⢰⣧⠘⠿⠟⠋⠁⠻⠘⣿⣧⡘⣿⣄⠡⠀⠀⡀⠆⡭⢨⢸⠟⢁⣾⣿⣿⣿⣿⣶⣾⡟⣿⢘⣿⣿⣿⣿⣿⣿⣧⠀⠀⣸⠀⠈⠃⠘⢿⣦⠀⢀⠀
⠁⠀⠀⠀⠀⠀⣰⣿⣿⡇⠘⢇⣿⣿⠀⡈⠻⣿⣿⡀⢷⠹⣿⣇⠘⠖⡀⠂⠸⠿⠦⠀⡒⢠⣴⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣾⡿⠿⣿⣿⣿⣿⡏⠁⠈⠉⠁⠀⢢⣄⣀⡙⠳⢤⣄
⠀⠀⠀⠂⠀⣾⣿⣿⣿⠀⣶⣄⢻⠃⠀⠿⠶⠌⠻⠧⠈⣦⠹⣿⣷⣄⢥⣦⡀⢿⣄⣠⣷⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠩⠒⠀⣼⣿⣿⣿⡇⠀⠀⠀⠀⠀⢸⣿⣿⣿⣶⣶⣶
⠀⠀⠀⢀⣼⣿⣿⣿⣿⡇⠘⣧⡀⢸⡀⢀⠉⠛⣛⡛⡀⣌⢧⠘⣿⣿⣷⣝⠻⣄⠈⢛⠻⠿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠁⠀⠀⠀⠀⣿⣿⣿⣿⢣⡆⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿
⠠⠀⡇⡄⣿⣿⣿⣿⣿⢣⣷⡜⠃⣼⡧⢈⡳⣦⠀⠴⠶⠸⣎⢣⡈⢿⣿⣿⣷⣍⠳⠆⠍⠓⠶⠾⢿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⣿⣿⣿⡏⣼⠁⠀⣠⠀⠀⣸⣿⣿⣿⣿⣿⣿
⡸⠃⠐⠀⣿⣿⣿⣿⣿⢸⣿⣷⠠⣿⡇⠀⠻⣦⡌⡁⣠⠄⢹⡆⠑⢄⠻⣿⣿⣿⣷⣤⡀⠒⢶⣶⣶⣿⣿⣿⣿⡇⢀⣤⣄⠑⢦⡀⣿⣿⠟⣸⣧⣾⣾⣿⠀⣰⣿⣿⣿⣿⣿⣿⣿
⢀⣤⠀⢀⣿⣿⣿⡿⠋⡐⣿⣿⡇⠛⣠⣷⣄⠐⢥⡀⠹⣈⣀⢻⣆⢮⡢⡙⢿⣏⡛⠿⠿⠷⠴⣭⡙⠛⠿⣿⣿⣿⡌⠙⣿⣷⣮⣇⢻⠟⡰⣿⣿⣿⣿⣿⣼⣿⣿⣿⣿⣿⣿⣿⣿
⣴⣿⡆⠶⣬⢻⣿⣄⢰⣿⣮⠻⣧⣤⠉⠻⠿⠿⠦⠍⠀⠙⠃⠀⢿⡷⠙⢮⡀⠙⢿⣄⠐⢶⣶⣶⣶⣿⣿⣿⣿⣿⣿⣦⣈⣙⡛⢿⠘⠀⠀⢬⡙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⡄⢴⣿⣿⠶⠘⠏⣴⢸⣿⡿⠱⠞⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣇⡆⠀⠉⠂⠀⠙⢦⡈⠹⣆⠀⠈⠉⠛⠛⠻⠿⠿⢿⣿⣿⡗⠀⠀⠀⠡⡄⢳⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣶⡄⣰⣿⣿⣷⣿⡆⠟⣠⢀⣴⣶⣆⢻⣶⣦⣄⡀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠐⠥⣈⠳⢄⠙⢷⣄⠀⠀⣀⣤⡶⠀⠀⠀⠀⣀⡀⠀⠀⠀⠈⢀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣷⣮⣍⣉⠈⢋⣚⣛⠁⢸⣿⣿⢿⣦⠹⣿⣿⣿⣿⣶⣤⣴⣤⡄⢀⠀⠀⢀⡀⢻⣦⣤⡀⠀⢀⣈⣛⠿⣿⡟⣁⠀⠀⠈⣎⢿⢇⡄⢿⡐⢀⠈⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡈⢹⣷⣄⡙⠧⢹⣿⣿⣿⣿⣿⣿⣿⡇⠟⣡⣶⣿⡇⠘⣻⢿⣷⣌⠲⣦⣽⣿⣾⡇⠻⣷⣦⡀⢸⡎⣼⡇⢸⣿⡏⠄⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢰⣿⣿⣿⣦⡘⢿⣿⣿⣿⣿⣿⠟⣡⣾⣿⣿⣿⣿⣄⠻⡀⠙⠻⣷⣌⡛⠿⣿⣿⣦⣽⣿⣿⢸⣷⠸⡇⢸⣿⣿⡄⠂⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠘⣩⣵⡶⣶⡆⠀⠹⣿⣿⣿⠇⣼⣿⣿⣿⣋⣉⣩⣿⣧⡈⠀⢐⢮⡛⢿⣶⣤⣉⣛⣿⠿⠏⠼⠿⡇⢃⣸⣿⣿⣷⡄⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⡜⢛⣅⣴⣿⣧⡉⠠⡀⠻⢃⡾⠟⣛⠻⠯⠩⠭⠭⣽⣿⣿⣦⡀⠁⠙⢷⣬⡛⢿⣿⣿⢋⣄⠀⠀⠈⠄⢿⣿⣿⣿⣷⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠻⢠⣾⣿⡿⠟⡩⠶⠛⠓⠈⢠⡀⠈⠛⠿⢿⣿⣿⣿⣷⣬⣲⣾⣿⣿⣆⠀⠙⢿⣿⣿⣿⡏⠀⠀⠉⠀⠀⢠⡀⠻⣿⣿⣿⠀⢿⣿⣿⣿⣿⣿⣿⣿⣿ {Style.RESET_ALL}
"""

# === Tools Functions ===

def port_scanner():
    target = input("Masukkan target IP/Domain: ")
    start = int(input("Mulai scan dari port: "))
    end = int(input("Sampai port: "))

    print(f"\n[🔍] Scanning {target} dari port {start} sampai {end}...\n")
    for port in range(start, end+1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            print(Fore.GREEN + f"[OPEN] Port {port} terbuka")
        sock.close()

def ip_lookup():
    ip = input("Masukkan IP/Domain: ")
    try:
        res = requests.get(f"http://ip-api.com/json/{ip}").json()
        print(Fore.YELLOW + "\n[🌍] Hasil Lookup:")
        for k, v in res.items():
            print(f"{k.capitalize()} : {v}")
    except:
        print(Fore.RED + "[❌] Gagal melakukan lookup")

def cek_ip_public():
    try:
        ip = requests.get("https://api64.ipify.org?format=json").json()["ip"]
        print(Fore.GREEN + f"[🌐] IP Publik Kamu: {ip}")
    except:
        print(Fore.RED + "[❌] Tidak bisa mengambil IP publik")

def ping_test():
    host = input("Masukkan IP/Domain: ")
    os.system(f"ping -c 4 {host}")

def subdomain_finder():
    domain = input("Masukkan domain: ")
    wordlist = ["www", "mail", "ftp", "test", "api"]
    print(Fore.YELLOW + f"\n[🔍] Mencari subdomain untuk {domain}...\n")
    for sub in wordlist:
        subdomain = f"{sub}.{domain}"
        try:
            socket.gethostbyname(subdomain)
            print(Fore.GREEN + f"[FOUND] {subdomain}")
        except:
            pass

def http_header():
    url = input("Masukkan URL (contoh: http://example.com): ")
    try:
        r = requests.get(url)
        print(Fore.YELLOW + "\n[📡] HTTP Headers:\n")
        for h, v in r.headers.items():
            print(f"{h}: {v}")
    except:
        print(Fore.RED + "[❌] Tidak bisa mengambil header")

def whois_lookup():
    domain = input("Masukkan domain: ")
    try:
        w = whois.whois(domain)
        print(Fore.YELLOW + "\n[📑] Whois Info:\n")
        print(w)
    except:
        print(Fore.RED + "[❌] Whois gagal")

def dns_lookup():
    domain = input("Masukkan domain: ")
    try:
        print(Fore.YELLOW + "\n[📡] DNS Records:\n")
        for qtype in ["A", "MX", "NS"]:
            answers = dns.resolver.resolve(domain, qtype)
            for rdata in answers:
                print(f"{qtype}: {rdata}")
    except:
        print(Fore.RED + "[❌] DNS Lookup gagal")

def traceroute():
    host = input("Masukkan IP/Domain: ")
    os.system(f"traceroute {host}")

def banner_grabber():
    target = input("Masukkan target IP/Domain: ")
    port = int(input("Port: "))
    try:
        s = socket.socket()
        s.connect((target, port))
        s.send(b"HEAD / HTTP/1.1\r\n\r\n")
        banner = s.recv(1024)
        print(Fore.GREEN + f"[INFO] Banner dari {target}:{port}\n{banner.decode(errors='ignore')}")
        s.close()
    except:
        print(Fore.RED + "[❌] Tidak bisa grab banner")


# === Main Menu ===
while True:
    os.system("clear")
    print(banner)
    print(Fore.CYAN + "=== Menu Vioo Ganteng===")
    print("""
[1] Port Scanner
[2] IP Lookup
[3] Cek IP Publik
[4] Ping Test
[5] Subdomain Finder
[6] HTTP Header Grabber
[7] Whois Lookup
[8] DNS Lookup
[9] Traceroute
[10] Banner Grabber
[11] Keluar
""")
    pilih = input("Pilih menu: ")

    if pilih == "1":
        port_scanner()
    elif pilih == "2":
        ip_lookup()
    elif pilih == "3":
        cek_ip_public()
    elif pilih == "4":
        ping_test()
    elif pilih == "5":
        subdomain_finder()
    elif pilih == "6":
        http_header()
    elif pilih == "7":
        whois_lookup()
    elif pilih == "8":
        dns_lookup()
    elif pilih == "9":
        traceroute()
    elif pilih == "10":
        banner_grabber()
    elif pilih == "11":
        print(Fore.MAGENTA + "Keluar...")
        break
    else:
        print(Fore.RED + "Pilihan tidak valid!")

    input(Fore.CYAN + "\nTekan Enter untuk kembali ke menu...")
