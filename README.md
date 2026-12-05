# Alperia Bolletta per Home Assistant
![Scheda della dashboard](https://raw.githubusercontent.com/massitate/ha-alperia-bolletta/main/docs/sheda.jpg.jpg)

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

I valori predefiniti sono quelli di una bolletta Alperia recente: **controllali e sostituiscili con quelli della tua bolletta** (vedi "Aggiornare le tariffe").

### Se il sensore non compare nell'elenco
Un helper appena creato non ha ancora valore né unità di misura e può non comparire. Aspetta che il contatore dei prelievi aumenti (si popola al primo prelievo dalla rete) e riprova.

## 4. Aggiornare le tariffe

Le tariffe si modificano da **Impostazioni → Dispositivi e servizi → Alperia Bolletta → Configura**. Dopo il salvataggio l'integrazione si ricarica da sola e i sensori si ricalcolano con i nuovi valori.

Tutti i valori vanno copiati da una **bolletta Alperia**, usando gli stessi nomi che ci trovi scritti. Come separatore decimale usa il **punto** (per esempio `0.014642`).

### Dove sono le voci nella bolletta

- **Lo "Scontrino dell'energia":** il riepilogo, con *Quota Consumi*, *Quota Fissa*, *Quota Potenza*, *Accise e IVA*, *Totale bolletta* e *Totale da pagare*.
- **Le pagine di dettaglio:** *Spesa per la vendita di energia elettrica*, *Spesa per la rete*, *Accise*, *Oneri generali di sistema* e *Dettaglio IVA*. È qui che trovi i prezzi unitari.
- **Il "Box dell'offerta":** le caratteristiche dell'offerta, compresa la data di scadenza delle condizioni economiche.

La posizione delle pagine può cambiare da una bolletta all'altra: cerca i titoli delle sezioni.

### Corrispondenza campo per campo

| Campo in Configura | Dove trovarlo nella bolletta | Quanto cambia |
|---|---|---|
| **Potenza impegnata (kW)** | Intestazione dello Scontrino: *Potenza impegnata* | Solo se cambi la potenza del contatore |
| **Prezzo energia F0 (€/kWh)** | *Spesa per la vendita di energia elettrica* → *quota per consumi* → riga **"Prezzo fisso - F0"** | Fisso per tutta la durata del contratto, se l'offerta è a prezzo fisso. Se l'offerta è variabile va aggiornato ogni mese |
| **Perdite di rete** | Stessa sezione, riga **"Prezzo Perdite di rete - Prezzo fisso - F0"**: la quantità è una percentuale dei kWh (0,10 = 10%) | Non cambia: è fissata dal contratto |
| **Dispacciamento (€/kWh)** | Stessa sezione, riga **"Art. 48 TIV (corrispettivo a copertura dei costi di dispacciamento e approvvigionamento della capacità) - F0"**. Lo stesso valore è nel *Box dell'offerta*, alla voce "prezzo dispacciamento F0" | **Cambia ogni mese** |
| **Rete + oneri, quota consumi (€/kWh)** | Somma dei costi unitari delle righe *Variabile*: **T3 DIS**, **UC3**, **UC6** (*Spesa per la rete*) e **ARIM**, **ASOS** (*Oneri generali di sistema*) | Cambia quando ARERA aggiorna le tariffe |
| **Quota fissa vendita (€/mese)** | *Spesa per la vendita di energia elettrica* → *quota fissa* → riga **"Oneri CVS"** | Fissa per la durata del contratto |
| **Quota fissa rete (€/mese)** | *Spesa per la rete* → *quota fissa* → riga **"T1 DIS - Fissa"** | Cambia quando ARERA aggiorna le tariffe |
| **Quota potenza (€/kW al mese)** | Scontrino, **"Quota Potenza"**, colonna Prezzo medio (€/kW) | Cambia quando ARERA aggiorna le tariffe |
| **Accisa (€/kWh)** | *Dettaglio imposte e accise* → **"Accisa energia elettrica (assoggettato)"**, colonna Costo unitario | Cambia solo se cambia la legge |
| **IVA (0,10 = 10%)** | *Dettaglio IVA* → **"Iva ridotta 10%"**, colonna Aliquota | Cambia solo se cambia la legge |
| **Canone TV (€ a rata)** | **"Canone di abbonamento alla televisione per uso privato"** (tra gli *Altri addebiti*) | Cambia solo se cambia l'importo del canone |
| **Rate canone TV** | Non è nella bolletta: il canone si paga in 10 rate, da gennaio a ottobre | Non cambia |

**Nota su "Rete + oneri, quota consumi":** nello Scontrino, alla riga "di cui spese per la rete e gli oneri generali di sistema", c'è anche un *Prezzo medio*, ma è il totale delle righe (ognuna arrotondata al centesimo) diviso i kWh: dipende dai kWh di quella bolletta e con pochi consumi si allontana dal valore vero. Esempio di ottobre 2026: con 83 kWh il prezzo medio è 0,048072, la somma dei costi unitari 0,011900 + 0,002760 + 0,000070 + 0,001638 + 0,031515 = **0,047883**, uguale per tutti perché sono tariffe ARERA. La somma dà al massimo pochi centesimi di scarto in qualunque mese; il prezzo medio può sbagliare di più nei mesi con consumi molto diversi.

### Le voci che cambiano davvero

**1. Dispacciamento: ogni mese.** È la voce che cambia più spesso. Lo trovi nella bolletta appena arrivata, alla riga "Art. 48 TIV" della *Spesa per la vendita di energia elettrica*. Nel *Box dell'offerta* compare come "prezzo dispacciamento F0" e può differire all'ultima cifra: usa il valore della riga di dettaglio.

**2. Rete e oneri di sistema, quota fissa di rete e quota potenza: quando ARERA aggiorna le tariffe.** Sono tariffe uguali per tutti i fornitori, stabilite dall'autorità, e non dipendono da Alperia. Le trovi in anticipo, rispetto alla bolletta, sul sito ARERA (il link è anche nelle condizioni tecnico economiche della tua offerta):
www.arera.it/consumatori/valori-rete-oneri-domestici-ee
Dopo un aggiornamento, il modo più semplice è guardare la prima bolletta con i nuovi valori e copiare i prezzi indicati nella tabella.

**3. Tutto il resto: raramente.** Prezzo energia (se l'offerta è a prezzo fisso), perdite di rete, quota fissa di vendita, accisa e IVA sono fissati dal contratto o dalla legge.

### Come aggiornare, passo per passo

1. Prendi l'ultima bolletta Alperia (anche in PDF dall'area clienti).
2. Apri **Impostazioni → Dispositivi e servizi → Alperia Bolletta → Configura**.
3. Per ogni campo che è cambiato, copia il valore dalla riga indicata nella tabella.
4. Clicca **Invia**. I sensori si ricalcolano subito.

### Controllo dopo l'aggiornamento

Per verificare di aver copiato tutto bene, confronta il risultato con una bolletta già emessa: inserisci gli stessi kWh e la stessa potenza e controlla che il **Totale bolletta** coincida con quello dello Scontrino. Differenze di pochi centesimi sono normali, per via degli arrotondamenti. Il canone TV, se presente, si somma al totale a parte.

### Durata del prezzo dell'energia

Se la tua offerta è a **prezzo fisso**, il prezzo dell'energia resta uguale fino alla scadenza delle condizioni economiche, indicata nel *Box dell'offerta* (e nelle condizioni tecnico economiche che hai firmato). Alla scadenza le condizioni possono cambiare, per esempio con un prezzo variabile legato a un indice: in quel caso il campo **Prezzo energia F0** va aggiornato a mano di mese in mese, altrimenti la stima risulterà inesatta.

## 5. Scheda per la dashboard

![Grafico a torta della bolletta](https://raw.githubusercontent.com/massitate/ha-alperia-bolletta/main/docs/grafico%20a%20torta%20.jpg)

**Requisito:** la torta usa **ApexCharts Card**. Installala da HACS (cerca "ApexCharts Card" e scarica), poi ricarica il browser con Ctrl+F5.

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
