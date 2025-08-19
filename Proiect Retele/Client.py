import socket

# Configurare client
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Crearea unui socket TCP
client_socket.connect(("localhost", 12345))  # Conectarea la server pe localhost, portul 12345

print("Conectat la server. Scrieți START pentru a începe jocul.")

while True:
    mesaj = input("Introduceți un mesaj: ")
    client_socket.sendall(mesaj.encode())  # Trimite mesajul către server

    raspuns = client_socket.recv(1024).decode()
    print(raspuns)

    if "câștigat" in raspuns or "Serverul a câștigat" in raspuns:
        print("Joc terminat. Scrieți START pentru a începe un joc nou.")
        continue
