# AEB HA TLS Certificate Expiration

Home-Assistant-Integration, die die **Restlaufzeit von TLS-Zertifikaten in Tagen** anzeigt.
Mehr nicht: keine Trust-Chain-, Hostnamen- oder Aussteller-Prüfung.

## Installation über HACS

1. HACS → Drei-Punkte-Menü → **Benutzerdefinierte Repositories**
2. URL `https://github.com/aebgit/ha-tls-expiration` eintragen, Kategorie **Integration**
3. „AEB HA TLS Certificate Expiration“ installieren und Home Assistant neu starten
4. Einstellungen → Geräte & Dienste → Integration hinzufügen → „AEB HA TLS Certificate Expiration“

## Einrichtung

Hostname und Port angeben (Standard 443). Pro Host wird ein eigener Eintrag angelegt.

## Sensor

| Entität | Beschreibung |
|---|---|
| `sensor.<host>_zertifikat_restlaufzeit` | Verbleibende Tage bis zum Ablauf, negativ wenn abgelaufen |

Attribut `expires_at`: genauer Ablaufzeitpunkt (ISO 8601, UTC).
Aktualisierung alle 6 Stunden. Selbstsignierte und abgelaufene Zertifikate werden ebenfalls gelesen.

## Beispiel-Automation

```yaml
trigger:
  - platform: numeric_state
    entity_id: sensor.example_com_zertifikat_restlaufzeit
    below: 14
action:
  - service: notify.notify
    data:
      message: "Zertifikat läuft in weniger als 14 Tagen ab!"
```
