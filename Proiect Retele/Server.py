import socket
import random


# Funcție pentru determinarea câștigătorului
def determina_castigator(opt_server, opt_client):
    reguli = {
        "P": "F",  # Piatra bate Foarfeca
        "F": "H",  # Foarfeca bate Hartia
        "H": "P"  # Hartia bate Piatra
    }
    if opt_server == opt_client:
        return "Egalitate"
    elif reguli[opt_client] == opt_server:
        return "Clientul câștigă"
    else:
        return "Serverul câștigă"


# Configurare server
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Crearea unui socket TCP
server_socket.bind(("localhost", 12345))  # Asocierea serverului cu localhost și portul 12345
server_socket.listen(1)

print("Serverul este pornit și așteaptă conexiuni...")

while True:
    # Acceptă o conexiune de la client
    conn, addr = server_socket.accept()
    print(f"Conexiune stabilită cu {addr}")

    scor_client = 0
    scor_server = 0
    runde = 0


    while True:

        mesaj = conn.recv(1024).decode()  # Primește mesajul de la client
        if mesaj == "START":
            opt_server = random.choice(["P", "H", "F"])

            # Trimite clientului un mesaj pentru a alege opțiunea sa
            conn.sendall("Serverul este pregătit. Alege o opțiune (P - Piatra, H - Hartie, F - Foarfeca):".encode())

            # Primește alegerea clientului
            alegere_client = conn.recv(1024).decode()

            if alegere_client not in ["P", "H", "F"]:
                # Trimite un mesaj de eroare dacă opțiunea este invalidă
                conn.sendall("Nu există o astfel de variantă. Verificați și introduceți din nou.".encode())
                continue

            rezultat = determina_castigator(opt_server, alegere_client)
            if rezultat == "Clientul câștigă":
                scor_client += 1
            elif rezultat == "Serverul câștigă":
                scor_server += 1

            runde += 1

            optiuni = {"P": "Piatra", "H": "Hartie", "F": "Foarfeca"}

            mesaj_runda = f"Serverul a ales: {optiuni[opt_server]}. Rezultatul rundei: {rezultat}.\n"

            # Verifică dacă cineva a câștigat jocul
            if scor_client == 2:
                mesaj_runda += f"Ai câștigat din {runde} încercări!"
                conn.sendall(mesaj_runda.encode())  # Trimite mesajul final clientului
                break
            elif scor_server == 2:
                mesaj_runda += "Serverul a câștigat!"
                conn.sendall(mesaj_runda.encode())  # Trimite mesajul final clientului
                break
            else:
                conn.sendall(mesaj_runda.encode())  # Continuă jocul dacă nu s-a decis câștigătorul
        else:
            # Dacă clientul nu a trimis comanda START, îi trimite un mesaj pentru a începe
            conn.sendall("Introduceți comanda START pentru a începe un joc.".encode())
    # Închide conexiunea cu clientul după terminarea jocului
    conn.close()
