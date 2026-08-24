Segundos = input("Por favor, entre com o número de segundos que deseja converter: ")
segundos = int(Segundos)

dias = segundos//86400
segundos = segundos%86400

horas = segundos//3600
segundos  = segundos%3600

minutos  = segundos // 60
segundos = segundos%60

print(dias, "dias,", horas, "horas,", minutos, "minutos e", segundos, "segundos.")

