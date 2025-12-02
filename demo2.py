import streamlit as st
 
 
def addieren(zahl1, zahl2):
    return zahl1 + zahl2
 
 
def multiplizieren(zahl1, zahl2):
    return zahl1 * zahl2
 
 
def subtrahieren(zahl1, zahl2):
    return zahl1 - zahl2
 
def potenzieren(zahl1, zahl2):
    return zahl1 ** zahl2
 
wert = 0
 
st.title("Funktionen")
st.header("Welcome")
 
c, d, e = st.columns(3)
 
with c:
    st.image("himmel.jpg")
with d:
    st.image("wasserfall.webp")
with e:
    st.image("bild.jpg.webp")
 
 
a, b = st.columns(2)
 
with a:
    n1 = st.number_input("Geben sie den ersten Wert ein", 1, 100)
 
with b:
    n2 = st.number_input("Geben sie den zweiten Werte ein", 1, 100)
 
# Auswahl der Funktion
auswahl = st.selectbox(
    "Wählen Sie eine Funktion", ["Addition", "Subtraktion", "Multiplikation", "Potenz"]
)
 
startButton = st.button("Berechnen!!")
 
if startButton:
    if auswahl == "addition":
        wert = addieren(n1, n2)
    elif auswahl == "Subtraktion":
        wert = subtrahieren(n1, n2)
    elif auswahl == "Multiplikation":
        wert = multiplizieren(n1, n2)
    elif auswahl == "Potenz":  
        wert = n1 ** n2
 
st.success(f"Das Ergebnis der {auswahl} ist: {wert}")
 
# 2 hoch 4 = 2 ** 4
 
 