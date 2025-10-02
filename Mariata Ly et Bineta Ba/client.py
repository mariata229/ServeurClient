import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect(('localhost', 12345))
except ConnectionRefusedError:
    print("Impossible de se connecter au serveur. Vérifiez que le serveur est lancé.")
    exit()

while True:
    valeur = input("Devinez le nombre entre 1 et 100 : ")

    # Vérifier que l'utilisateur a entré un nombre
    if not valeur.isdigit():
        print("Veuillez saisir un nombre valide.")
        continue

    try:
        client.send(valeur.encode())
        response = client.recv(1024).decode()
        if not response:
            print("Le serveur a fermé la connexion.")
            break
        print(response)
        if "Bravo" in response or "perdu" in response:
            break
    except ConnectionResetError:
        print("La connexion a été interrompue par le serveur.")
        break

client.close()
