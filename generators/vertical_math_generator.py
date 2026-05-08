#!/usr/bin/env python3
"""
Generátor PDF s příklady na počítání pod sebou (sčítání a odčítání).
Zobrazuje příklady ve svislém formátu s linkami pro výpočet.

Použití:
    python vertical_math_generator.py              # interaktivní režim
    python vertical_math_generator.py 20           # 20 příkladů (3místná čísla)
    python vertical_math_generator.py 30 -l 2      # 30 příkladů, 2místná čísla
    python vertical_math_generator.py 50 -l 4 -o test   # 50 příkladů, 4místná čísla

Požadavky:
    pip install reportlab
"""

import argparse
import random
import math
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib import colors


# ──────────────────────────────────────────────
# Generování příkladů
# ──────────────────────────────────────────────

def generuj_priklady(pocet: int, delka: int) -> list[tuple[int, str, int, int]]:
    """
    Vrací seznam n-tic (a, operace, b, výsledek).
    
    Args:
        pocet: Počet příkladů k vygenerování
        delka: Počet číslic v číslech (2-5)
    
    Returns:
        Seznam (a, op, b, vysledek) kde op je '+' nebo '−'
    """
    delka = max(2, min(5, delka))  # Omezit na 2–5 číslic
    min_val = 10 ** (delka - 1)
    max_val = 10 ** delka - 1
    
    priklady = []
    seen = set()
    
    while len(priklady) < pocet:
        op = random.choice(['+', '−'])
        
        if op == '+':
            a = random.randint(min_val, max_val)
            b = random.randint(min_val, max_val)
            # Součet nesmí překročit o víc než jednu číslici
            while a + b > 10 ** (delka + 1) - 1:
                b = random.randint(min_val, max_val)
        else:
            a = random.randint(min_val, max_val)
            b = random.randint(min_val, a)  # Zajistit, aby výsledek byl ≥ 0
        
        vysledek = a + b if op == '+' else a - b
        key = (a, op, b)
        
        if key not in seen:
            seen.add(key)
            priklady.append((a, op, b, vysledek))
    
    random.shuffle(priklady)
    return priklady


# ──────────────────────────────────────────────
# Barvy a formátování
# ──────────────────────────────────────────────

BARVA_CISLO = HexColor("#1a1a1a")
BARVA_OPERATOR = HexColor("#2563eb")
BARVA_LINKY = HexColor("#333333")
BARVA_BG = HexColor("#f8f8f8")


# ──────────────────────────────────────────────
# Vykreslování
# ──────────────────────────────────────────────

def vykresli_priklad(c: canvas.Canvas, x: float, y: float, a: int, op: str, b: int, cislo: int, sirka_cisla: float = 28):
    """
    Vykreslí jeden příklad ve svislém formátu bez rámečku.
    
    Layout:
        1.    245
              −87
             ____
    """
    # Výška řádku
    vyska_radku = 18
    
    # Číslo příkladu (vlevo, menší)
    c.setFont("Helvetica", 8)
    c.setFillColor(HexColor("#888888"))
    c.drawString(x - 14, y - 3, f"{cislo}.")
    
    # První číslo (a) - doprava zarovnáno
    a_str = str(a)
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(BARVA_CISLO)
    c.drawRightString(x + sirka_cisla, y - 1, a_str)
    
    # Operátor a druhé číslo (b)
    b_str = str(b)
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(BARVA_OPERATOR)
    c.drawString(x - 2, y - vyska_radku - 1, op)
    c.setFillColor(BARVA_CISLO)
    c.drawRightString(x + sirka_cisla, y - vyska_radku - 1, b_str)
    
    # Vodorovná čára
    c.setStrokeColor(BARVA_LINKY)
    c.setLineWidth(1.8)
    c.line(x - 6, y - vyska_radku - 9, x + sirka_cisla + 3, y - vyska_radku - 9)


def vykresli_stranku(c: canvas.Canvas, priklady: list, start_idx: int = 0, sloupce: int = 3) -> int:
    """
    Vykreslí příklady na jednu stránku ve sloupečkovém formátu (sloupec po sloupci).
    Optimalizuje rozestup pro plné zaplnění stránky bez plýtvání papírem.
    
    Returns: Index prvního příkladu na další stránce
    """
    sirka_stranky, vyska_stranky = A4
    
    # Minimální okraje
    margin_levý = 12
    margin_pravý = 12
    margin_horní = 12
    margin_dolní = 12
    
    # Usable area
    sirka_pouzitelna = sirka_stranky - margin_levý - margin_pravý
    vyska_pouzitelna = vyska_stranky - margin_horní - margin_dolní
    
    # Velikost jednoho sloupce
    sirka_sloupce = sirka_pouzitelna / sloupce
    
    # Spočítej, kolik příkladů máme na stránku (počet řádků se dynamicky přizpůsobí)
    # Každý příklad v rámečku je přibližně 50 bodů vysoký
    vyska_prikladu = 50
    radku_na_stranku = int(vyska_pouzitelna / vyska_prikladu)
    pocet_na_stranku = sloupce * radku_na_stranku
    
    # Spočítej, kolik příkladů zbývá na tuto stránku
    zbyvajicich = len(priklady) - start_idx
    
    # Pokud je málo příkladů, nastav počet řádků tak, aby se vešly
    if zbyvajicich < pocet_na_stranku:
        radku_na_stranku_actual = (zbyvajicich + sloupce - 1) // sloupce
    else:
        radku_na_stranku_actual = radku_na_stranku
    
    # Dynamicky spočítej výšku mezi příklady, abys zaplnila stránku rovnoměrně
    if radku_na_stranku_actual > 0:
        vyska_mezi_priklady = vyska_pouzitelna / radku_na_stranku_actual
    else:
        vyska_mezi_priklady = 60
    
    idx = start_idx
    for sl in range(sloupce):
        if idx >= len(priklady):
            break
        
        x_sloupce = margin_levý + sl * sirka_sloupce + 30
        y_start = vyska_stranky - margin_horní - vyska_mezi_priklady / 2
        
        for rad in range(radku_na_stranku_actual):
            if idx >= len(priklady):
                break
            
            a, op, b, vysledek = priklady[idx]
            y = y_start - rad * vyska_mezi_priklady
            vykresli_priklad(c, x_sloupce, y, a, op, b, idx + 1)
            idx += 1
    
    return idx


# ──────────────────────────────────────────────
# Hlavní funkce
# ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Generátor PDF s příklady na počítání pod sebou.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Příklady:
  %(prog)s 20              Vygeneruje 20 příkladů s 3místnými čísly
  %(prog)s 30 -l 2         30 příkladů se 2místnými čísly
  %(prog)s 40 -l 4 -c 4    40 příkladů, 4místná čísla, 4 sloupce
  %(prog)s 50 -o test      50 příkladů → test.pdf
        """
    )
    
    parser.add_argument(
        "pocet",
        nargs="?",
        type=int,
        help="Počet příkladů (default: 30)"
    )
    parser.add_argument(
        "-l", "--delka",
        type=int,
        default=3,
        choices=[2, 3, 4, 5],
        help="Délka čísel: 2=dvouciferná, 3=tříciferná atd. (default: 3)"
    )
    parser.add_argument(
        "-c", "--sloupce",
        type=int,
        default=3,
        help="Počet sloupců na stránku (default: 3)"
    )
    parser.add_argument(
        "-o", "--output",
        default="priklady",
        help="Název výstupního souboru bez .pdf (default: priklady)"
    )
    
    args = parser.parse_args()
    
    # Interaktivní režim, pokud chybí argument
    if args.pocet is None:
        try:
            args.pocet = int(input("Kolik příkladů chceš? [30]: ") or "30")
        except ValueError:
            args.pocet = 30
    
    pocet = max(1, min(1000, args.pocet))
    
    print(f"Generuji {pocet} příkladů ({args.delka}místná čísla, {args.sloupce} sloupců)…")
    priklady = generuj_priklady(pocet, args.delka)
    
    # Výpočet počtu stran
    radku_na_stranku = 7  # Přibližná hodnota pro A4
    pocet_na_stranku = args.sloupce * radku_na_stranku
    pocet_stran = math.ceil(pocet / pocet_na_stranku)
    
    # Vytvoření PDF
    vystup = f"{args.output}.pdf"
    c = canvas.Canvas(vystup, pagesize=A4)
    
    idx = 0
    for strana_idx in range(pocet_stran):
        idx = vykresli_stranku(c, priklady, idx, args.sloupce)
        if idx < pocet:
            c.showPage()
    
    c.save()
    print(f"✓ Vygenerováno {pocet} příkladů na {pocet_stran} stránku/stránkách → {vystup}")


if __name__ == "__main__":
    main()
