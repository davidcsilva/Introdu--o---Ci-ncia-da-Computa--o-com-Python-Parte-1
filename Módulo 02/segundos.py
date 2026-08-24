total_segundos = int(input("Por favor, entre com o número de segundos que deseja converter: "))

dias = total_segundos // 86400
resto_segundos = total_segundos % 86400

horas = resto_segundos // 3600
resto_segundos = resto_segundos % 3600

minutos = resto_segundos // 60
segundos = resto_segundos % 60

print(f"{dias} dias, {horas} horas, {minutos} minutos e {segundos} segundos.")