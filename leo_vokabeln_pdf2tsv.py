#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 15:06:17 2026

@author: teschke
Hier wird eine PDF-Datei, die im chde-Vokabeltrainer bei LEO erstellt wurde,
in eine tsv-Datei konvertiert. Sie hat drei Spalten: Schriftzeichen, Pinyin
und deutsche Seite. Die Schwierigkeit besteht darin, dass in manchen
Einträgen der Text über zwei Zeilen geht, auf einer oder auf bieden Seiten. 
In dem Fall muss eine sprachliche Analyse durchgeführt werden, um
die Pinyin- und deutschen Text-Teile (span) zu unterscheiden. Beide stehen 
in 10 pt. Die Schriftzeichen sind klar erkannbar an der größeren Schriftart 
mit 16 pt. 
Die Auszeichnungen stehen in 8 pt und werden nicht konvertiert. 
Orthografischen Varianten werden ebenfall nicht übernommen. Man erkennt
sie an dem Wort "auch", dass ich 8 pt steht. Die darauffolgende
Variante steht wieder in 10 pt und das muss erkannt werden, damit
sie nicht konvertiert wird. 

"""

import pymupdf
import re

# Es wird nur bis zum ersten Vokal mit Tonzeichen gesucht, dann ist klar, dass 
# es sich um ein Pinyin-Wort handelt. 
# Reg-Ex für Pinyin kompilieren. Passiert hier im Main-Teil und nicht in einer 
# Funktion, damit nur einmal kompiliert wird. 
# Es wird ausgeschlossen, dass gleich in der ersten Silbe Ton null.
Silbenkern = r"[üieaou]?[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜńňḿ]"
Silbenansatz = r"[a-zA-Z]?[h]?"
PINYIN_RE = re.compile(rf"{Silbenansatz}{Silbenkern}") 

def ausgeben(outl):
    kz = outl[0][:outl[0].index(" ")]
    py = outl[1].strip()      # kommt wahrscheinlich nicht vor, aber man weiß ja nie
    dt = ""
    #print("\n", outl[2:])   
    for i in outl[2:]:
        # geschützter Trennstrich und manchmal steht dahin noch ein Minus
        i = re.sub("[ ]*\xa0(- )?", "",i ) 
       # print(i)
        if re.match(PINYIN_RE, i):
            #print("Match!:" + i)
            py += " " + i        
        else:
            dt += i
    return kz + "\t" + py + "\t" + dt + "\n"

def read_page(page):
    outstring = ""
    # read page text as a dictionary, suppressing extra spaces in CJK fonts
    blocks = page.get_text("dict", flags=11)["blocks"]
    outl = []
    skip = False
    for b in blocks:  # iterate through the text blocks
        
        for l in b["lines"]:  # iterate through the text lines. b["lines"] is a list
       #     print("\n", l)
            for s in l["spans"]:  # iterate through the text spans
                # die ganzen Tags in 8 pt Fontsgröße fliegen raus 
                # Sonderfall ist "auch", weil dann der nächste Span zwar in 
                # 10 pt ist, aber der Inhalt überflüssig ist. Deshalb skip
                if s['size'] == 8.0 and s['text'] == 'auch:': # "[]8.0:   # ??? auch einbauen?
                    skip = True
                    continue
                if s['size'] == 8.0:  
                    continue
                if skip: 
                    skip = False
                    continue
                
                # Leerer Text kommt in der Kopfzeile mit Grafik vor. Übrigens, 
                # die Fußzeile hat 8 pt Fontgröße und fliegt daher sowieso raus
                if s['text'] == []:   
                    continue
                if s['size'] == 16.0:  #  Schrifzeichen stehen in 16 pt.
                    if outl :  outstring += ausgeben(outl)  # Bei ersten Durchlauf 
                    # ist outausgeben(outl)
                    outl = []
                    outl.append(s['text'])
                else:
                    outl.append(s['text'])
                   # print(s['text'])
    outstring += ausgeben(outl)    # damit auch die letzte Zeile augegeben wird
    return outstring

def maincall(fname):
    z = ""
    with pymupdf.open(fname) as doc:  # open document
        for page in doc:
            z += read_page(page) 
    outfile = fname.replace(".PDF", ".csv")        
    outfile = outfile.replace(".pdf", ".csv")
    with open(outfile, "w", encoding="utf-8") as f:
        f.write(z)
    return outfile

if __name__ == "__main__":
    """Einziger Unterschied zur maincall: Dort wird Ergebnis in Datei
    gespeichert. Hier wird es ausgegeben."""
    fname = "Kl6_S1.pdf"
    #fname = sys.argv[1]  # get document filename
    #fname = "Kl5.pdf"
    with pymupdf.open(fname) as doc:  # open document
        for page in doc:
            z = read_page(page) 
        print(z)

