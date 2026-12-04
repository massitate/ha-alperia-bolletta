# Alperia Bolletta (Home Assistant)

Integrazione personalizzata che stima la bolletta mensile Alperia (offerta Smile Easy Summer, mercato libero) dai kWh consumati nel mese, con le stesse formule del foglio di calcolo.

## Sensori creati
- **Bolletta stimata (con canone TV)** – totale da pagare; negli attributi il dettaglio (quota consumi, fissa, potenza, accise, IVA, canone).
- **Bolletta stimata (senza canone TV)**
- **Costo medio al kWh**

## Installazione con HACS
1. HACS → menu ⋮ → **Repository personalizzate**.
2. Inserisci l'URL di questa repository, categoria **Integrazione**.
3. Scarica "Alperia Bolletta" e riavvia Home Assistant.
4. Impostazioni → Dispositivi e servizi → Aggiungi integrazione → **Alperia Bolletta**.

## Sensore dei consumi mensili
L'integrazione vuole un sensore con i kWh del **mese corrente** (che si azzera a inizio mese). Crealo con l'helper **Misuratore di consumo (Utility Meter)**: sorgente = il sensore energia prelevata dalla rete, ciclo = mensile.

## Tariffe
I valori predefiniti sono quelli della bolletta di ottobre 2026. Dispacciamento, rete e oneri, quota fissa e potenza cambiano nel tempo: aggiornali da Dispositivi e servizi → Alperia Bolletta → Configura.

## Limiti
Stima: non sostituisce la bolletta. Il canone TV è calcolato in base al mese (rate da gennaio a ottobre).
