password = input("masukan password:" )

huruf_besar = False
angka = False
simbol = False

for karakter in password:
    if karakter.isupper():
        huruf_besar = True

    elif karakter.isdigit():
        angka = True

    elif not karakter.isalnum():
        simbol = True
      
if len(password) >= 8 and huruf_besar and angka and simbol:
    print("Password kuat")

elif len(password) >= 8: 
    print("Password sedang")
else:
    print("Password tidak memenuhi syarat") 
