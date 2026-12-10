import random, sys

participants = []

while True:
    name = input("Nome do participante (digite 'sair' para sair): ").strip().lower()
    if name == "sair":
        break
    if name and name not in participants:
        participants.append(name)

if len(participants) < 3:
    sys.exit("\nPor favor, insira 3 ou mais participantes")

receivers = participants.copy()
while any(giver == receiver for giver, receiver in zip(participants, receivers)):
    random.shuffle(receivers)

assignments = dict(zip(participants, receivers))
pending = set(participants)

while pending:
    giver = input("\nNome da pessoa que dará um presente: ").strip().lower()

    if giver not in participants:
        print(f"{giver} não está presente no amigo secreto. Por favor, insira seu nome novamente")
    elif giver not in pending:
        print(f"{giver} já tirou um amigo secreto. Por favor, insira outro nome")
    else:
        with open("secret_friend.txt", "w") as file:
            file.write(assignments[giver])

        print("Descobra seu amigo secreto no arquivo 'secret_friend.txt'")
        pending.remove(giver)