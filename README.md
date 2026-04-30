# Logical Expression Evaluator — Appunti

## 1. Introduzione

Il progetto implementa un sistema completo per l’analisi, la valutazione e la minimizzazione di espressioni logiche proposizionali.

Dato un input testuale (ad esempio `A AND (B OR C)`), il sistema esegue una pipeline composta da:

- analisi lessicale (tokenizer)
- analisi sintattica (parser)
- costruzione dell’AST
- valutazione logica
- generazione della truth table
- estrazione dei mintermini
- minimizzazione tramite Quine-McCluskey e Petrick
- verifica della minimalità
- visualizzazione tramite mappa di Karnaugh

L’obiettivo è fornire una rappresentazione strutturata e una forma ottimizzata dell’espressione.

---

## 2. Architettura del sistema

Il sistema è organizzato in moduli indipendenti, ciascuno responsabile di una fase della pipeline:


Input → Tokenizer → Parser → AST → Evaluator
→ Truth Table → Minterms → Minimization
→ Minimality → Karnaugh Map


Questa separazione garantisce modularità, riusabilità e facilità di testing.

---

## 3. Rappresentazione interna: Abstract Syntax Tree

L’espressione logica viene rappresentata come un **Abstract Syntax Tree (AST)**.

- I nodi interni rappresentano operatori logici (`AND`, `OR`, `NOT`, ecc.)
- Le foglie rappresentano variabili o costanti (`TRUE`, `FALSE`)

Esempio:


```
A AND (B OR C)

        AND
       /   \
      A     OR
           /  \
          B    C
```

Il file `node.py` definisce la struttura del nodo e i metodi di supporto (`is_variable`, `is_constant`, ecc.).

---

## 4. Analisi lessicale e sintattica

### Tokenizer (`tokenizer.py`)

Trasforma la stringa in una sequenza di token:


"A AND B" → [VAR:A, AND, VAR:B]


Supporta:

- operatori: `NOT`, `AND`, `OR`, `XOR`, `NAND`, `NOR`, `IMPLIES`, `IFF`
- costanti: `TRUE`, `FALSE`
- parentesi

---

### Parser (`logic_parser.py`)

Il parser è di tipo **recursive descent** e rispetta la precedenza degli operatori:


IFF < IMPLIES < OR < XOR < NOR < AND < NAND < NOT


Costruisce l’AST garantendo:

- corretta associatività
- gestione delle parentesi
- rilevazione di errori sintattici

---

## 5. Valutazione dell’espressione

Il modulo `evaluator.py` valuta ricorsivamente l’AST.

Esempi:

- `AND`: `left AND right`
- `NOT`: `NOT operand`
- `IMPLIES`: `NOT A OR B`
- `IFF`: equivalenza logica

Il risultato è un valore booleano (`True` / `False`).

---

## 6. Truth Table e mintermini

### Truth Table (`truth_table.py`)

Genera tutte le combinazioni possibili delle variabili (2ⁿ) e valuta l’espressione per ciascuna.

Può anche mostrare i risultati delle sotto-espressioni intermedie.

---

### Minterms (`minterms.py`)

Estrae gli indici delle combinazioni per cui la funzione è vera.

Esempi:

- `A OR B → [1, 2, 3]`
- `TRUE → [0]`
- `FALSE → []`

Questo passaggio è fondamentale per la minimizzazione.

---

## 7. Minimizzazione booleana

La minimizzazione è implementata tramite:

- **Quine-McCluskey** → generazione degli implicanti primi
- **Petrick’s Method** → selezione della copertura minima

File principali:

- `quine_mccluskey.py`
- `qm_*`
- `minimize.py`

---

### Output della minimizzazione

Il sistema produce due forme:

#### Forma verbosa

(A AND C) OR (A AND B)


#### Forma compatta (algebra booleana)

AC + AB


La forma compatta è più adatta alla rappresentazione tramite Karnaugh map.

---

## 8. Verifica della minimalità

Il problema principale è che operatori come `XOR` o `NAND` non sono direttamente confrontabili con la forma SOP.

### Soluzione adottata

1. **Normalizzazione** (`normalize.py`)
   - converte tutte le espressioni in termini di `AND`, `OR`, `NOT`

2. **Funzione di costo**

costo = (numero di termini OR, numero di letterali)


3. **Criterio**

original_cost ≤ minimized_cost


Questo permette di considerare anche forme fattorizzate (es. `A(B + C)`) come equivalenti o migliori della forma SOP.

---

## 9. Karnaugh Map

Il modulo `kmap.py` genera mappe di Karnaugh per 2–4 variabili.

Caratteristiche:

- utilizzo del **Gray code**
- disposizione corretta delle celle
- coerenza con i mintermini

Esempio:


```
AB\CD   00  01  11  10
-----------------------
00       1   1   0   1
01       0   0   1   0
10       1   1   1   1
11       1   1   1   1
```

...


La mappa è utile per visualizzare la funzione e validare la minimizzazione.

---

## 10. Programma principale

Il file `main.py` coordina l’intero processo:

1. input utente
2. tokenizzazione
3. parsing
4. stampa AST
5. truth table
6. mintermini
7. minimizzazione
8. analisi di minimalità
9. Karnaugh map

Include gestione degli errori sintattici e runtime.

---

## 11. Testing

Il file `test_program.py` esegue test automatici su:

- costanti (`TRUE`, `FALSE`)
- operatori base
- tautologie e contraddizioni
- espressioni complesse
- errori sintattici

Verifica:

- correttezza dei mintermini
- coerenza della minimizzazione
- validità della K-map

---

## 12. Conclusioni

Il progetto realizza un sistema completo per la manipolazione di espressioni logiche, integrando:

- parsing formale
- valutazione semantica
- ottimizzazione booleana
- rappresentazione compatta

Punti di forza:

- architettura modulare
- supporto per operatori avanzati
- minimizzazione automatica
- doppia rappresentazione (verbosa e compatta)

Limiti:

- Karnaugh limitata a 4 variabili
- criterio di minimalità basato su metrica strutturale

Nel complesso, il sistema può essere visto come un **mini-compilatore logico**, che unisce teoria dell’algebra booleana e implementazione pratica.