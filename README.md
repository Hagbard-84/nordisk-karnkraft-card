
# Nordisk kärnkraft för Home Assistant

Visa hur mycket el Sveriges sex kärnreaktorer producerar just nu, direkt på din Home Assistant-dashboard.

Nordisk kärnkraft är en Home Assistant-integration med ett tillhörande dashboardkort som visar aktuell effekt och status för Sveriges sex kärnreaktorer.

Integrationen hämtar data från Nordisk Kärnkrafts öppna API och skapar automatiskt sensorer i Home Assistant.

Paketet innehåller:

- En **Home Assistant-integration** som hämtar effekt och status för Oskarshamn 3, Ringhals 3 och 4 samt Forsmark 1, 2 och 3.
- 6 sensorer för reaktorernas effekt.
- 6 sensorer för reaktorernas status.
- En sensor för den sammanlagda svenska kärnkraftens effekt.
- Ett **dashboardkort** som visar total effekt, en stapel per reaktor och aktuell status.

> **Inte en officiell del av nordiskkarnkraft.se.** Lukas Wiklund, som driver sidan, har bidragit med kod, men projektet underhålls av Hagbard. Datan hämtas från sidans öppna API.

## Krav

- Home Assistant.
- Home Assistant Marketplace.
- Internetanslutning för att hämta data från API:et.

## Installation

### 1. Öppna Home Assistant Marketplace

Klicka på knappen nedan för att öppna Nordisk kärnkraft i Home Assistant Marketplace.

[![Open in Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=Hagbard-84&repository=nordisk-karnkraft-card&category=integration)

Följ instruktionerna i Marketplace för att lägga till och installera integrationen.

### 2. Starta om Home Assistant

När installationen är klar startar du om Home Assistant så att integrationen och dashboardkortet laddas.

### 3. Lägg till integrationen

1. Gå till **Inställningar → Enheter och tjänster**.
2. Klicka på **Lägg till integration**.
3. Sök efter **Nordisk kärnkraft**.
4. Välj integrationen och följ instruktionerna.

När integrationen har lagts till börjar den hämta data automatiskt.

### 4. Kontrollera sensorerna

Integrationen skapar totalt 13 sensorer:

**Effektsensorer:**

- `sensor.oskarshamn_3_effekt`
- `sensor.ringhals_3_effekt`
- `sensor.ringhals_4_effekt`
- `sensor.forsmark_1_effekt`
- `sensor.forsmark_2_effekt`
- `sensor.forsmark_3_effekt`

**Statussensorer:**

- `sensor.oskarshamn_3_status`
- `sensor.ringhals_3_status`
- `sensor.ringhals_4_status`
- `sensor.forsmark_1_status`
- `sensor.forsmark_2_status`
- `sensor.forsmark_3_status`

**Totalsensor:**

- `sensor.svensk_karnkraft_total_effekt`

Du hittar sensorerna under **Utvecklarverktyg → Tillstånd**.

Effektsensorerna visar produktionen i MW (megawatt).

### 5. Lägg till dashboardkortet

Dashboardkortet installeras och registreras automatiskt av integrationen.

Du behöver alltså inte:
- Kopiera någon JavaScript-fil manuellt.
- Skapa någon `www`-mapp.
- Lägga till någon resurs under Dashboards → Resurser.

Gör så här för att lägga till kortet:

1. Öppna din dashboard.
2. Välj **Redigera dashboard**.
3. Klicka på **Lägg till kort**.
4. Välj **Manuellt**.
5. Klistra in följande YAML-konfiguration:

```yaml
type: custom:nordisk-karnkraft-card
title: Svensk kärnkraft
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

6. Klicka på **Spara**.

Nu visas Nordisk kärnkraft på din dashboard.

Om du klickar på en reaktor i listan öppnas dess historik.

## Utseenden

![screenshot](https://github.com/Hagbard-84/nordisk-karnkraft-card/blob/main/assets/karnkraft_varianter.png?raw=true)

Kortet har fyra olika utseenden. Välj utseende med `variant:` i kortets YAML-konfiguration.

Om inget utseende anges används `bars` som standard.

| `variant` | Utseende |
|---|---|
| `bars` | Total effekt, en kolumn per reaktor och en lista under. |
| `compact` | Smalt kort med total effekt och en tunn stapel per reaktor, med korta namn (O3, R3, R4, F1, F2, F3). Passar där du har lite plats. |
| `rows` | Total effekt och en lista där varje reaktor har en egen framstegsstapel. |
| `ring` | En ring med ett segment per reaktor och total effekt i mitten, med listan under. |

Exempel:

```yaml
type: custom:nordisk-karnkraft-card
variant: ring
reactors:
  # Samma lista som i exemplet ovan
```

I `bars` och `ring` är segmenten lika stora som standard.

Lägg till `equal_width: false` om storleken ska följa varje reaktors maxeffekt.

## Sensorernas attribut

Varje effektsensor har följande attribut:

| Attribut | Beskrivning |
|---|---|
| `max` | Reaktorns maximala effekt i MW. |
| `utilization` | Reaktorns aktuella utnyttjandegrad i procent. |
| `status` | Reaktorns aktuella status. |

Totalsensorn har följande attribut:

| Attribut | Beskrivning |
|---|---|
| `capacity` | Den sammanlagda maxeffekten i MW. |
| `utilization` | Den sammanlagda utnyttjandegraden i procent. |
| `reactors_found` | Antalet reaktorer som hittades i API-svaret. |

## Statusar

Integrationen översätter API:ets statusar till svenska:

| Status | Betydelse |
|---|---|
| I drift | Reaktorn producerar enligt normal drift. |
| Reducerad effekt | Reaktorn producerar med reducerad effekt. |
| Startar upp | Reaktorn är på väg upp i effekt. |
| Sänker effekt | Reaktorn är på väg ner i effekt. |
| Underhåll | Reaktorn är under underhåll. |
| Fel | Ett fel har rapporterats. |
| Orsak okänd | Statusen är okänd. |

## Uppdatering

Integrationen hämtar automatiskt ny data var femte minut.

Du behöver inte starta någon separat tjänst eller något add-on.

Om API:et tillfälligt inte går att nå hanteras felet av integrationens data coordinator och ett nytt försök görs vid nästa uppdatering.

## Felsökning

- **Integrationen syns inte i Marketplace.** Kontrollera att installationen har slutförts och att du använder rätt Marketplace-länk.
- **Integrationen går inte att lägga till.** Kontrollera att Home Assistant har startats om efter installationen.
- **Sensorerna saknas.** Kontrollera att integrationen är tillagd under Inställningar → Enheter och tjänster.
- **Kortet visar "Custom element doesn't exist".** Kontrollera att integrationen är installerad och att Home Assistant har startats om. Prova även att ladda om webbläsaren helt med Ctrl+Shift+R.
- **Kortet visar "Saknar data".** Kontrollera att sensorerna finns och att integrationen kan hämta data från API:et.
- **Effekt eller status uppdateras inte.** Kontrollera att Home Assistant har internetanslutning och att datakällan fungerar.

Om problemet kvarstår får du gärna öppna ett ärende här:

https://github.com/Hagbard-84/nordisk-karnkraft-card/issues

## Att tänka på

- Sidan är ett hobbyprojekt som någon annan driver och betalar för. Integrationen hämtar data var femte minut. Undvik att skapa onödiga ytterligare anrop till API:et.
- Datan visas i befintligt skick och kan vara försenad. Använd den inte för beslut där riktigheten är viktig.
- Sensorerna hanteras av Home Assistant-integrationen.
- Effekten anges i MW.
- Status och effekt beror på informationen som tillhandahålls av datakällan.

## Datakälla och tack

Data: [Nordisk kärnkraft](https://www.nordiskkarnkraft.se), licensierad under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

MIT-licensen gäller koden, inte datan.

Tack till Lukas Wiklund, som driver sidan och har bidragit med anslutningen till API:et.

## Licens

MIT. Se [LICENSE](LICENSE).

Copyright (c) 2026 Hagbard.
