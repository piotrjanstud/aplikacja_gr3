with open('requirements.txt', 'w') as f:
    f.write('matplotlib>=3.5.0\nstreamlit>=1.10.0\n')
print('Zapisano requirements.txt!')
app_code = """import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

st.set_page_config(page_title="Interaktywny Święty Mikołaj", layout="centered")
st.title("Święty Mikołaj z workiem prezentów 🎅")
st.write("Dostosuj Mikołaja za pomocą panelu bocznego i zobacz zmiany na rysunku!")

# --- PANEL BOCZNY (KONTROLA) ---
st.sidebar.header("Ustawienia Mikołaja")

# 1. Grzeczność -> Liczba prezentów
level_grzecznosci = st.sidebar.slider("Poziom grzeczności (%)", min_value=0, max_value=100, value=70, step=10)

# Wyznaczenie liczby prezentów na podstawie grzeczności
if level_grzecznosci < 20:
    liczba_prezentow = 0
elif level_grzecznosci < 50:
    liczba_prezentow = 1
elif level_grzecznosci < 80:
    liczba_prezentow = 3
else:
    liczba_prezentow = 6

# 2. Wygląd brody i włosów
kolor_brody = st.sidebar.color_picker("Kolor brody i futra czapki", "#FFFFFF")
styl_brody = st.sidebar.selectbox("Styl brody", ["Klasyczna puszysta", "Długa", "Młodzieżowy zarost", "Brak brody"])

# --- GENEROWANIE RYSUNKU ---
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-150, 150)
ax.set_ylim(-150, 150)
ax.set_aspect('equal')
ax.axis('off')

# TŁO - Nocne niebo
rect_sky = patches.Rectangle((-150, -150), 300, 300, color='#1a1c4b', zorder=1)
ax.add_patch(rect_sky)

# ŚNIEG (Ziemia)
snow_ground = patches.Ellipse((0, -150), 400, 150, color='white', zorder=2)
ax.add_patch(snow_ground)

# GWIAZDY na niebie
gwiazdy = [(-120, 100), (-80, 120), (-30, 90), (40, 110), (110, 80), (130, 120), (-100, 50), (90, 40)]
for g in gwiazdy:
    ax.plot(g[0], g[1], '*', color='yellow', markersize=8, zorder=2)

# WOREK Z PREZENTAMI (Brązowy)
worek = patches.Circle((-60, -40), 45, color='#8B4513', zorder=3)
ax.add_patch(worek)

# Wiązanie worka
wiązanie = patches.Ellipse((-45, -5), 20, 12, color='#CD853F', angle=30, zorder=4)
ax.add_patch(wiązanie)

# RYSOWANIE PREZENTÓW (Zależnie od grzeczności)
kolory_prezentow = ['#228B22', '#FFD700', '#FF4500', '#9370DB', '#00CED1']

# Współrzędne dla prezentów (wystających z worka lub leżących obok)
pozycje_prezentow = [
    # (x, y, szerokosc, wysokosc, kat, kolor, zorder)
    (-70, 5, 30, 30, 15, '#228B22', 3),       # Prezent 1 (główny w worku)
    (-45, 10, 25, 25, -10, '#FF4500', 3.1),    # Prezent 2 (w worku)
    (-120, -110, 35, 30, 0, '#FFD700', 2.5),   # Prezent 3 (na ziemi po lewej)
    (-90, -120, 25, 25, 5, '#9370DB', 2.5),    # Prezent 4 (na ziemi)
    (110, -125, 30, 30, -5, '#00CED1', 2.5),   # Prezent 5 (na ziemi po prawej)
    (-110, -85, 20, 20, 20, '#FF4500', 2.6)    # Prezent 6 (mniejszy na ziemi)
]

for i in range(min(liczba_prezentow, len(pozycje_prezentow))):
    pos = pozycje_prezentow[i]
    # Pudełko
    pudlo = patches.Rectangle((pos[0], pos[1]), pos[2], pos[3], color=pos[5], angle=pos[4], zorder=pos[6])
    ax.add_patch(pudlo)
    # Wstążka (uproszczony pionowy pasek)
    srodek_x = pos[0] + pos[2]/2 - 4
    pasek = patches.Rectangle((srodek_x, pos[1]), 8, pos[3], color='red' if pos[5] != '#FF4500' else 'white', angle=pos[4], zorder=pos[6] + 0.5)
    ax.add_patch(pasek)

# SPODNIE / NOGAWKI
nogawka_lewa = patches.Rectangle((5, -100), 20, 35, color='#d32f2f', zorder=2.8)
nogawka_prawa = patches.Rectangle((55, -100), 20, 35, color='#d32f2f', zorder=2.8)
ax.add_patch(nogawka_lewa)
ax.add_patch(nogawka_prawa)

# NOGI (czarne buty)
but_lewy = patches.Ellipse((15, -100), 24, 14, color='black', zorder=2.9)
but_prawy = patches.Ellipse((65, -100), 24, 14, color='black', zorder=2.9)
ax.add_patch(but_lewy)
ax.add_patch(but_prawy)

# BRZUCH MIKOŁAJA
brzuch = patches.Circle((40, -40), 55, color='#d32f2f', zorder=3)
ax.add_patch(brzuch)

# RĘCE
reka_lewa = patches.Ellipse((-10, -35), 35, 18, angle=140, color='#d32f2f', zorder=4)
reka_prawa = patches.Ellipse((90, -35), 35, 18, angle=40, color='#d32f2f', zorder=4)
ax.add_patch(reka_lewa)
ax.add_patch(reka_prawa)

# RĘKAWICZKI
rekawica_lewa = patches.Circle((-23, -20), 10, color='black', zorder=4.5)
rekawica_prawa = patches.Circle((103, -20), 10, color='black', zorder=4.5)
ax.add_patch(rekawica_lewa)
ax.add_patch(rekawica_prawa)

# Pas Mikołaja
pas = patches.Rectangle((-12, -45), 104, 12, color='black', angle=0, zorder=4)
ax.add_patch(pas)
klamra = patches.Rectangle((34, -49), 20, 20, fill=False, edgecolor='gold', linewidth=4, zorder=5)
ax.add_patch(klamra)

# 3. DOSTOSOWANA BRODA
if styl_brody == "Klasyczna puszysta":
    broda = patches.Circle((40, 10), 30, color=kolor_brody, zorder=4)
    ax.add_patch(broda)
elif styl_brody == "Długa":
    broda_elipsa = patches.Ellipse((40, -5), 30, 55, color=kolor_brody, zorder=4)
    ax.add_patch(broda_elipsa)
elif styl_brody == "Młodzieżowy zarost":
    broda_zarost = patches.Ellipse((40, 18), 35, 18, color=kolor_brody, zorder=4)
    ax.add_patch(broda_zarost)
# Jeśli 'Brak brody', po prostu pomijamy rysowanie

# GŁOWA (Twarz)
twarz = patches.Circle((40, 25), 22, color='#ffdbac', zorder=5)
ax.add_patch(twarz)

# OCZY
oko_lewe = patches.Circle((32, 28), 2.5, color='black', zorder=6)
oko_prawe = patches.Circle((48, 28), 2.5, color='black', zorder=6)
ax.add_patch(oko_lewe)
ax.add_patch(oko_prawe)

# RUMIEŃCE i NOS
nos = patches.Circle((40, 20), 4, color='red', zorder=6)
ax.add_patch(nos)
rumieniec_lewy = patches.Circle((26, 18), 3, color='#ff9999', alpha=0.6, zorder=6)
rumieniec_prawy = patches.Circle((54, 18), 3, color='#ff9999', alpha=0.6, zorder=6)
ax.add_patch(rumieniec_lewy)
ax.add_patch(rumieniec_prawy)

# FUTRO NA CZAPCE (Używa wybranego koloru włosów)
futro = patches.Ellipse((40, 44), 48, 12, color=kolor_brody, zorder=6)
ax.add_patch(futro)

# CZAPKA
czapka = patches.Polygon([[18, 45], [62, 45], [40, 85]], color='#d32f2f', zorder=5)
ax.add_patch(czapka)

# POMPON (Również dopasowany do koloru futra/włosów)
pompon = patches.Circle((40, 87), 8, color=kolor_brody, zorder=6)
ax.add_patch(pompon)

# Informacja o prezentach pod rysunkiem
st.sidebar.info(f"Liczba prezentów dla grzecznego dziecka: {liczba_prezentow}")
if liczba_prezentow == 0:
    st.sidebar.warning("Oj! Trzeba być bardziej grzecznym, żeby dostać prezenty! 😮")

st.pyplot(fig)
"""

with open('app.py', 'w') as f:
    f.write(app_code)
print('Zapisano app.py!')
