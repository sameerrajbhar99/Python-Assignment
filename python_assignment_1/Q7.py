#Q7. ASk the user for a temperature in celsius (string input). Convert it to float,then calculate and print temperature in Fehrenheit
#Conversion formula: FahrenheitTemp = (CelsiusTemp * (9/5)) + 32

Celsius_Temp = input("Enter the Celsius Temperature:")

# Celsius converting into Fahrenheit according to formula
Fahrenheit_temp = (float(Celsius_Temp) * (9/5)) + 32

print(Fahrenheit_temp)