lado = float(input("Digite o valor correspondente ao lado de um quadrado: "))

perimetro = lado * 4
area = lado ** 2

print(f"perímetro: {int(perimetro) if perimetro.is_integer() else perimetro} - área: {int(area) if area.is_integer() else area}")