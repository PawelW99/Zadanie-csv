import sys
import csv


def main():
    if len(sys.argv) < 3:
        sys.stderr.write("Blad: Oczekiwano pliku wejsciowego i wyjsciowego.\n")
        sys.stderr.write("Uzycie: python reader.py <plik_wejsciowy> <plik_wyjsciowy> [zmiana_1]...\n")
        return

    plik_wejsciowy = sys.argv[1]
    plik_wyjsciowy = sys.argv[2]
    zmiany = sys.argv[3:]

    try:
        zawartosc = []
        with open(plik_wejsciowy, newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                zawartosc.append(row)
    except FileNotFoundError:
        sys.stderr.write(f"Blad: Plik wejsciowy '{plik_wejsciowy}' nie znaleziony.\n")
        return

    for zmiana in zmiany:
        try:
            x_str, y_str, wartosc = zmiana.split(',', 2)

            x = int(x_str)
            y = int(y_str)

            if y < 0 or y >= len(zawartosc):
                sys.stderr.write(f"Niepoprawny wiersz y={y} dla zmiany '{zmiana}'. Pomijam.\n")
                continue

            if x < 0 or x >= len(zawartosc[y]):
                sys.stderr.write(f"Niepoprawna kolumna x={x} dla zmiany '{zmiana}'. Pomijam.\n")
                continue

            zawartosc[y][x] = wartosc

        except ValueError:
            sys.stderr.write(f"Niepoprawny format '{zmiana}'. Oczekiwano 'x,y,wartosc'.\n")
        except IndexError:
            sys.stderr.write(f"Niepoprawny format '{zmiana}'. Oczekiwano 'x,y,wartosc'.\n")
        except Exception as e:
            sys.stderr.write(f"Blad: Nieznany blad przy zmianie '{zmiana}'. Szczegoly: {e}\n")


    print("Zmodyfikowana zawartosc")
    for row in zawartosc:
        print(",".join(row))

    try:
        with open(plik_wyjsciowy, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(zawartosc)
        print(f"Zawartosc zapisana pomyslnie do pliku '{plik_wyjsciowy}'.")

    except Exception as e:
        sys.stderr.write(f"Blad: Nie udalo sie zapisac pliku '{plik_wyjsciowy}'. Szczegoly: {e}\n")


if __name__ == "__main__":
    main()