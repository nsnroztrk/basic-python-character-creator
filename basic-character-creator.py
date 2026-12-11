#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 17:50:11 2026

@author: nisanurozturk
"""

# 1-Karakter oluşturalım

karakterin_adi=input("Karakterin adını giriniz:")
karakterin_yasi=int(input("Karakterin yaşını giriniz:"))
karakterin_gucu=int(input("Karakterin gücünü giriniz(1-100):"))

karakter={
    "Ad":karakterin_adi,
    "Yaş":karakterin_yasi,
    "Güç":karakterin_gucu
}
print(karakter)

# 2-Karakterin eşyaları
esya1="Silah"
esya2="Koruma Kalkanı"
esya3="Mermi"
esyalar=["Silah","Koruma Kalkanı","Mermi"]
#print("Karakterin Eşyaları:",esyalar)
print(esyalar[0])
esyalar.append("Telsiz")
print("Karakterin Eşyaları:",esyalar)

# 3-Oyuna Giriş Kontrolü
if karakterin_yasi>=18:
    print("Oyuna katılabilirsin!")
    
if karakterin_gucu>70:
    print("Çok güçlü bir karakter!")

if karakterin_yasi>=18 and karakterin_gucu>50:
    print("Zorlu göreve katılabilirsin!")
    
    
# 4-Özel Yetenek
demet=("Hızlı","Dayanıklı")
#print(demet)
print(demet[1])
#print(demet[0])






































