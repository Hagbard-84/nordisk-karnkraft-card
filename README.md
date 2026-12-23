# Nordisk kärnkraft för Home Assistant

Effekt och status för Sveriges sex kärnreaktorer som sensorer, med ett eget dashboardkort.

> **Inte en officiell del av nordiskkarnkraft.se.** Lukas Wiklund, som driver sidan, har bidragit med kod till en tidigare version. Projektet underhålls av Hagbard.

## Installation med HACS

1. HACS → tre prickar → **Anpassade arkiv**. Lägg in `https://github.com/Hagbard-84/nordisk-karnkraft-card` med typen **Integration**.
2. Ladda ner **Nordisk kärnkraft** och starta om Home Assistant.
3. **Inställningar → Enheter och tjänster → Lägg till integration → Nordisk kärnkraft**.
4. Ladda om webbläsaren (Ctrl+Shift+R) och lägg till kortet på en dashboard. Ingen resurs behövs.

## Kort

```yaml
type: custom:nordisk-karnkraft-card
variant: bars   # bars, compact, rows eller ring
reactors:
  - entity: sensor.oskarshamn_3_effekt
    status_entity: sensor.oskarshamn_3_status
    name: Oskarshamn 3
  - entity: sensor.ringhals_3_effekt
    status_entity: sensor.ringhals_3_status
    name: Ringhals 3
  - entity: sensor.ringhals_4_effekt
    status_entity: sensor.ringhals_4_status
    name: Ringhals 4
  - entity: sensor.forsmark_1_effekt
    status_entity: sensor.forsmark_1_status
    name: Forsmark 1
  - entity: sensor.forsmark_2_effekt
    status_entity: sensor.forsmark_2_status
    name: Forsmark 2
  - entity: sensor.forsmark_3_effekt
    status_entity: sensor.forsmark_3_status
    name: Forsmark 3
```

## Byta från add-onet

1. Avinstallera add-onet och ta bort dess databas i Add-on-butiken.
2. Ta bort resursen `/local/nordisk-karnkraft-card.js` och filen i `/config/www/`.
3. Starta om Home Assistant, så att de gamla sensorerna försvinner.
4. Installera integrationen enligt ovan. Sensorerna får samma namn, så kortet fungerar som förut.

## Datakälla

Data: [Nordisk kärnkraft](https://www.nordiskkarnkraft.se), CC BY 4.0. Hämtas var 5:e minut. MIT-licensen gäller koden, inte datan.
