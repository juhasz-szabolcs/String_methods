"""
1️⃣ Kis- és nagybetűssé alakítás – névformázás
Feladat: Kérj be egy felhasználónevet a regisztrációhoz, majd jelenítsd meg háromféleképpen:
- nagybetűs (pl. címkén vagy azonosítóban),
- kisbetűs (pl. email összehasonlításhoz),
- csak az első betű nagy (személyes üdvözlésnél).
"""

felhasznalonev = input("Kérlek add meg a felhasználóneved: ")

nagybetus_szo = felhasznalonev.upper()
print(f"Csupa nagybetűs: {nagybetus_szo}")

kisbetus_szo = felhasznalonev.lower()
print(f"Csupa kis betűs {kisbetus_szo}")

nagy_kezdobetus_szo = felhasznalonev.capitalize()
print(f"Nagy kezdőbetűs {nagy_kezdobetus_szo}")