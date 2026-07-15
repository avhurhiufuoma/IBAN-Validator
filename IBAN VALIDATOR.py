# Official IBAN lengths
iban_lengths = {
    "AD": 24, "AE": 23, "AL": 28, "AT": 20,
    "AZ": 28, "BA": 20, "BE": 16, "BG": 22,
    "BH": 22, "BI": 16, "BJ": 28, "BR": 29,
    "BY": 28, "CF": 27, "CG": 27, "CH": 21,
    "CI": 28, "CM": 27, "CR": 22, "CV": 25,
    "CY": 28, "CZ": 24, "DE": 22, "DJ": 27,
    "DK": 18, "DO": 28, "DZ": 24, "EE": 20,
    "EG": 29, "ES": 24, "FI": 18, "FO": 18,
    "FR": 27, "GA": 27, "GB": 22, "GE": 22,
    "GF": 27, "GI": 23, "GL": 18, "GP": 27,
    "GQ": 27, "GR": 27, "GT": 28, "GW": 25,
    "HN": 28, "HR": 21, "HU": 28, "IE": 22,
    "IL": 23, "IQ": 23, "IS": 26, "IT": 27,
    "JO": 30, "KM": 27, "KW": 30, "KZ": 20,
    "LB": 28, "LC": 32, "LI": 21, "LT": 20,
    "LU": 20, "LV": 21, "MA": 28, "MC": 27,
    "MD": 24, "ME": 22, "MF": 27, "MG": 27,
    "MK": 19, "ML": 28, "MQ": 27, "MR": 27,
    "MT": 31, "MU": 30, "MZ": 25, "NC": 27,
    "NE": 28, "NI": 32, "NL": 18, "NO": 15,
    "PF": 27, "PK": 24, "PL": 28, "PM": 27,
    "PS": 29, "PT": 25, "QA": 29, "RE": 27,
    "RO": 24, "RS": 22, "SA": 24, "SC": 31,
    "SD": 18, "SE": 24, "SI": 19, "SK": 24,
    "SM": 27, "SN": 28, "ST": 25, "SV": 28,
    "TD": 27, "TF": 27, "TG": 28, "TL": 23,
    "TN": 24, "TR": 26, "UA": 29, "VA": 22,
    "VG": 24, "XK": 20
}

country = input("Enter your country code (e.g. GB, DE, NG): ").upper()
iban = input("Enter your IBAN: ").replace(" ", "").upper()

if country not in iban_lengths:
    print("This country does not use the IBAN standard.")

elif not iban.startswith(country):
    print("The IBAN does not belong to the specified country.")

elif len(iban) != iban_lengths[country]:
    print(f"The IBAN should contain {iban_lengths[country]} characters.")

elif not iban.isalnum():
    print("The IBAN contains invalid characters.")

else:
    iban = iban[4:] + iban[:4]

    iban2 = ""

    for ch in iban:
        if ch.isdigit():
            iban2 += ch
        else:
            iban2 += str(ord(ch) - ord('A') + 10)

    if int(iban2) % 97 == 1:
        print("IBAN is valid.")
    else:
        print("IBAN is invalid.")
