# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:20:28 2026

@author: USER
"""

sold = {}
kinds = {}
rows = []

try:
    with open("snacks.txt") as file:
        for line in file:
            parts = line.strip().split(",")

            name = parts[0]
            snack = parts[1]

            try:
                amount = int(parts[2])
            except ValueError:
                continue

            rows.append([name, snack, amount])
            sold[name] = amount

            if snack not in kinds:
                kinds[snack] = []

            kinds[snack].append(name)

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds.get("chips", [])))

    with open("big.txt", "w") as file:
        for row in rows:
            if row[2] >= 3:
                file.write(row[0] + "\n")

except FileNotFoundError:
    print("File not found.")

