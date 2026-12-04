# Alperia Bolletta per Home Assistant

Integrazione personalizzata che **stima la bolletta mensile dell'elettricità Alperia** (mercato libero, offerta *Smile Easy Summer*) a partire dai kWh prelevati dalla rete nel mese. Usa le stesse formule del foglio di calcolo: quota consumi, quota fissa, quota potenza, accise, IVA e canone TV.

> È una **stima** e non sostituisce la bolletta. Non è un progetto ufficiale di Alperia né di Home Assistant.

## Cosa crea

Tre sensori:

| Sensore | Cosa mostra |
|---|---|
| Bolletta stimata (con canone TV) | Totale da pagare. Negli *attributi* c'è il dettaglio: `kwh_mese`, `quota_consumi`, `quota_fissa`, `quota_potenza`, `accise`, `iva`, `canone_tv`, `totale_bolletta`, `costo_medio_kwh` |
| Bolletta stimata (senza canone TV) | Totale della sola bolletta |
| Costo medio al kWh | Totale bolletta diviso i kWh del mese (alto nei mesi con pochi consumi, perché i costi fissi pesano di più) |

## 1. Installazione (HACS)

1. In Home Assistant apri **HACS** → menu a tre puntini → **Repository personalizzate**.
2. Incolla l'indirizzo di questa repository, tipo **Integrazione**, e clicca **Aggiungi**.
3. Cerca **Alperia Bolletta**, clicca **Scarica** e **riavvia Home Assistant**.

> HACS riesce a leggere la repository solo se è **pubblica**.

## 2. Il sensore dei consumi mensili (importante)

L'integrazione ha bisogno di un sensore che conti i **kWh del mese corrente** e si azzeri a inizio mese. Si crea con l'helper **Misuratore di consumo**:

1. Impostazioni → Dispositivi e servizi → **Helper** → **Crea helper** → **Misuratore di consumo**.
2. **Sensore di ingresso:** l'energia **prelevata dalla rete** (per esempio "Energy Imported" del tuo contatore).
3. **Ciclo di ripristino:** Mensile. Offset 0. Nessuna tariffa.

**Attenzione:** non usare il consumo totale della casa. La bolletta conta solo l'energia presa dalla rete: se hai fotovoltaico o batteria, il consumo totale è molto più alto e la stima verrebbe sbagliata.

Come controllare: nella Dashboard Energia, il valore "Consumo dalla rete" di un mese deve essere vicino ai kWh fatturati in bolletta.

## 3. Configurazione

1. Impostazioni → Dispositivi e servizi → **Aggiungi integrazione** → **Alperia Bolletta**.
2. Scegli il sensore mensile creato prima e controlla le tariffe e la potenza impegnata (kW).

I valori predefiniti sono quelli della bolletta di ottobre 2026.

### Se il sensore non compare nell'elenco
Un helper appena creato non ha ancora valore né unità di misura e può non comparire. Aspetta che il contatore dei prelievi aumenti (si popola al primo prelievo dalla rete) e riprova.

## 4. Aggiornare le tariffe

Alcune voci cambiano nel tempo. Aggiornale da Impostazioni → Dispositivi e servizi → Alperia Bolletta → **Configura**, copiando i valori dalla bolletta (pagina del dettaglio):

- **Dispacciamento** (€/kWh): cambia ogni mese.
- **Rete + oneri di sistema** (€/kWh), **quota fissa rete**, **quota potenza**: cambiano quando ARERA aggiorna le tariffe.
- Prezzo energia, quota fissa vendita, accisa e IVA cambiano raramente.

Il **canone TV** si somma per le prime rate dell'anno (di default da gennaio a ottobre, come in bolletta).

## 5. Scheda per la dashboard

Nella cartella `dashboard` trovi `scheda_bolletta.yaml`, una scheda pronta con totale, costo medio e dettaglio delle voci.

1. Apri la dashboard, clicca la **matita** in alto a destra e poi **Aggiungi scheda** → **Manuale**.
2. Incolla il contenuto del file, **dopo aver cambiato i nomi delle entità** (vedi sotto), e salva.

### I nomi delle entità cambiano da installazione a installazione
Nella scheda compaiono tre nomi di sensore, che dipendono dal tuo Home Assistant (per esempio dall'area assegnata al dispositivo):

- `sensor.camera_matrimoniale_alperia_bolletta_bolletta_stimata_con_canone_tv`
- `sensor.camera_matrimoniale_alperia_bolletta_bolletta_stimata_senza_canone_tv`
- `sensor.camera_matrimoniale_alperia_bolletta_costo_medio_al_kwh`

Per trovare i tuoi: Impostazioni → Dispositivi e servizi → Alperia Bolletta → clicca un'entità → ingranaggio → **ID entità**. Poi sostituisci nel file la parte che cambia, ad esempio `camera_matrimoniale`.

## Limiti

- Valido per l'offerta e le voci della bolletta Alperia indicate sopra. Altre offerte possono avere formule diverse.
- Il canone TV è calcolato in base al mese.
- Il costo medio al kWh non è significativo a inizio mese, con pochi kWh.
