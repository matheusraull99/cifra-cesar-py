#!/usr/bin/env python3
def cesar(texto, shift, decode=False):
    if decode: shift = -shift
    result = []
    for c in texto:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result.append(chr((ord(c)-base+shift)%26+base))
        else:
            result.append(c)
    return "".join(result)

def forca_bruta(texto):
    print("\nForça bruta — todas as rotações:")
    for s in range(1,26):
        print(f"  ROT-{s:2}: {cesar(texto, s, decode=True)}")

def main():
    print("=== Cifra de César ===")
    while True:
        print("\n[1] Cifrar  [2] Decifrar  [3] Força bruta  [4] Sair")
        op = input("> ")
        if op in ("1","2"):
            texto = input("Texto: ")
            try: shift = int(input("Deslocamento (1-25): "))
            except ValueError: print("Inválido"); continue
            r = cesar(texto, shift, decode=(op=="2"))
            print(f"  Resultado: {r}")
        elif op == "3":
            texto = input("Texto cifrado: ")
            forca_bruta(texto)
        elif op == "4": break

if __name__ == "__main__":
    main()
