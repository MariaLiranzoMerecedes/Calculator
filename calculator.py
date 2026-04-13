#Titulo
print("Welcome to Global Dimention, try you money value here.") 

#Estructura de la Funcion
def exchange_money(budget, exchange_rate):
    return budget / exchange_rate

budget = 30

#Funcionamiento
print("Japón (Yenes):", exchange_money(budget, 0.0075))
print("Brasil (Reales):", exchange_money(budget, 0.20))
print("Corea del Sur (Won):", exchange_money(budget, 0.00075))
print("Estados Unidos (Dólares):", exchange_money(budget, 1))
print("México (Pesos mexicanos):", exchange_money(budget, 0.059))
print("Canadá (Dólares canadienses):", exchange_money(budget, 0.74))
print("Alemania (Euros):", exchange_money(budget, 1.16))
print("Reino Unido (Libras):", exchange_money(budget, 1.27))