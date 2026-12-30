from pathlib import Path

if not Path("records.txt").exists():
    with open("records.txt", "w", encoding="utf-8") as file:
        file.write("Aruzhan Sadykova;league;won;18;LEA-101\n")
        file.write("Dias Bekov;friendly;lost;7;FRI-102\n")
        file.write("Aruzhan Sadykova;league;lost;12;LEA-103\n")
        file.write("Mira Omarova;friendly;won;24;FRI-104\n")
        file.write("Timur Aliyev;league;won;10;LEA-105\n")
        file.write("Dias Bekov;league;won;15;LEA-106\n")
        file.write("Mira Omarova;friendly;lost;5;FRI-107\n")
        file.write("Nurlan Iskakov;league;lost;20;LEA-108\n")

print("records.txt is ready")