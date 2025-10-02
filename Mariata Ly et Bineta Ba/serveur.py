import socket
import random

# Configuration du serveur
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 12345))
server.listen()
print(" Attente de la connexion...")

client, address = server.accept()
print(f"Connexion de {address}")

valeur_a_deviner = random.randint(1, 100)
tentatives = 0
max_tentatives = 5

# Ouvrir le fichier pour sauvegarder les tentatives
with open("historique.txt", "a") as fichier:
    while tentatives < max_tentatives:
        try:
            data = client.recv(1024)
            if not data:
                break  # le client a fermé la connexion
            valeur = int(data.decode())
        except ValueError:
            client.send("Erreur : veuillez envoyer un nombre valide.".encode())
            continue
        except ConnectionResetError:
            print("Connexion perdue avec le client.")
            break

        tentatives += 1
        fichier.write(f"Client {address[0]}:{address[1]} - Tentative {tentatives} : {valeur}\n")

        if valeur == valeur_a_deviner:
            client.send("Bravo, vous avez deviné le nombre !".encode())
            break
        elif valeur < valeur_a_deviner:
            client.send("Le nombre est plus grand. Essayez encore.".encode())
        else:
            client.send("Le nombre est plus petit. Essayez encore.".encode())

    # Si le client n'a pas trouvé après max_tentatives
    if tentatives >= max_tentatives and valeur != valeur_a_deviner:
        client.send(f"Vous avez perdu ! Le nombre était {valeur_a_deviner}.".encode())

client.close()
server.close()
