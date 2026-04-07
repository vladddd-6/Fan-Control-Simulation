import time

def get_fan_speed(temp, tinta):
    eroare = temp - tinta
    if eroare < 0 :
        return 0
    
    viteza=eroare*5
    
    if viteza > 100:
        viteza = 100

    return viteza

temp_actuala = 60
tinta_actuala= 75

for i in range(30): # valoare random de simulare
    temp_actuala += 3
    viteza=get_fan_speed(temp_actuala, tinta_actuala)
    temp_actuala -= (viteza/10)
    
    print(f"Secunda{i+1}: Temp = {temp_actuala:.2f} grade C | Ventilator: {viteza}%")
    time.sleep(0.3)