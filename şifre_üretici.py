import argparse
import secrets
import string


def sifre_uret(uzunluk=16, buyuk=True, rakam=True, sembol=True):
    karakterler = string.ascii_lowercase
    zorunlu = [secrets.choice(string.ascii_lowercase)]

    if buyuk:
        karakterler += string.ascii_uppercase
        zorunlu.append(secrets.choice(string.ascii_uppercase))
    if rakam:
        karakterler += string.digits
        zorunlu.append(secrets.choice(string.digits))
    if sembol:
        semboller = "!@#$%^&*()-_=+"
        karakterler += semboller
        zorunlu.append(secrets.choice(semboller))

    if uzunluk < len(zorunlu):
        raise ValueError(f"Uzunluk en az {len(zorunlu)} olmalı.")

    kalan = [secrets.choice(karakterler) for _ in range(uzunluk - len(zorunlu))]
    sifre = zorunlu + kalan
    secrets.SystemRandom().shuffle(sifre)

    return "".join(sifre)


def guc_degerlendir(sifre):
    puan = 0
    if len(sifre) >= 12:
        puan += 1
    if len(sifre) >= 16:
        puan += 1
    if any(c.isupper() for c in sifre):
        puan += 1
    if any(c.isdigit() for c in sifre):
        puan += 1
    if any(not c.isalnum() for c in sifre):
        puan += 1

    if puan <= 1:
        return "Zayıf"
    if puan <= 2:
        return "Orta"
    if puan <= 3:
        return "Güçlü"
    return "Çok güçlü"


def main():
    parser = argparse.ArgumentParser(description="Güvenli şifre üretici")
    parser.add_argument("-u", "--uzunluk", type=int, default=16, help="Şifre uzunluğu")
    parser.add_argument("-n", "--adet", type=int, default=1, help="Kaç şifre üretilsin")
    parser.add_argument("--buyuk-yok", action="store_true", help="Büyük harf kullanma")
    parser.add_argument("--rakam-yok", action="store_true", help="Rakam kullanma")
    parser.add_argument("--sembol-yok", action="store_true", help="Sembol kullanma")
    args = parser.parse_args()

    if args.adet < 1:
        parser.error("--adet değeri en az 1 olmalı.")

    try:
        for _ in range(args.adet):
            sifre = sifre_uret(
                args.uzunluk,
                buyuk=not args.buyuk_yok,
                rakam=not args.rakam_yok,
                sembol=not args.sembol_yok,
            )
            print(f"{sifre}  ({guc_degerlendir(sifre)})")
    except ValueError as hata:
        parser.error(str(hata))


if __name__ == "__main__":
    main()