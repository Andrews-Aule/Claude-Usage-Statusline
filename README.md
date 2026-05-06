# Claude CLI — Usage Statusline

> 🇬🇧 [English](#english) | 🇮🇹 [Italiano](#italiano)

---

<a name="english"></a>
## 🇬🇧 English

Shows **rate-limit usage % + reset time** in the Claude Code bottom status bar.

```
user@host:/path/to/project | claude-sonnet-4-6 | [████░░░░] 48% ↺ 14:32
```

- Progress bar: 5-hour usage window
- Color: green < 70% → yellow < 90% → red ≥ 90%
- `↺ HH:MM`: time when the 5h window resets
- Cached: last known % shown between sessions (no flicker)

### Requirements

- Claude Code CLI (any version with `statusLine` support)
- Python 3 (`python3` in PATH)

### Install

**1. Copy files**

```bash
cp statusline.py ~/.claude/statusline.py
cp statusline-command.sh ~/.claude/statusline-command.sh
chmod +x ~/.claude/statusline-command.sh
mkdir -p ~/.claude/daily_tokens
```

**2. Add to `~/.claude/settings.json`**

Open (or create) `~/.claude/settings.json` and add the `statusLine` block:

```json
{
  "statusLine": {
    "type": "command",
    "command": "bash /home/YOUR_USER/.claude/statusline-command.sh"
  }
}
```

Replace `YOUR_USER` with your actual username (run `echo $USER` to check).  
If `settings.json` already has content, merge the `statusLine` key into the existing object.

**3. Restart Claude Code**

Close and reopen Claude Code. The status bar at the bottom should now show usage.

### How it works

Claude Code calls the `statusLine` command on every render, passing a JSON blob on stdin:

```json
{
  "rate_limits": {
    "five_hour": {
      "used_percentage": 48.2,
      "resets_at": 1746619200
    }
  },
  "model": { "display_name": "claude-sonnet-4-6" },
  "workspace": { "current_dir": "/home/user/project" }
}
```

`statusline.py` reads this, formats the bar + color + reset time, and prints one ANSI line.  
If `rate_limits` is absent (between renders), it reads from a local cache (`~/.claude/daily_tokens/rl_cache.json`) so the display stays stable.

### Files

| File | Purpose |
|------|---------|
| `statusline.py` | Main script — parses stdin JSON, outputs ANSI status line |
| `statusline-command.sh` | Thin wrapper — captures stdin, calls python3 |
| `settings-snippet.json` | Snippet to paste into `~/.claude/settings.json` |

### Troubleshooting

**Bar shows `[--------] --%`**  
Rate limit data not yet received. Use Claude Code for a moment — after the first exchange the data populates and caches.

**`python3: command not found`**  
Install Python 3 or change `python3` in `statusline-command.sh` to the correct path (e.g. `python3.11`).

**Status bar not appearing**  
Verify `settings.json` is valid JSON (`python3 -m json.tool ~/.claude/settings.json`). Check the path in `command` matches where you copied the files.

**Wrong username or hostname**  
Script uses `$USER` env var and `socket.gethostname()`. Both are standard — should work on Linux/macOS/WSL.

### Customization

Edit `statusline.py`:

- **Bar width**: change `8` in `round(p / 100 * 8)` and `'░' * (8 - filled)`
- **Color thresholds**: change `90` / `70` in the `if p >= 90` block
- **Time format**: change `'%H:%M'` in `strftime()`
- **Remove user@host prefix**: delete the first segment of the `print()` call

### License

MIT — do whatever you want.

---

<a name="italiano"></a>
## 🇮🇹 Italiano

Mostra **percentuale di utilizzo rate-limit + orario di reset** nella barra di stato in fondo a Claude Code.

```
user@host:/path/to/project | claude-sonnet-4-6 | [████░░░░] 48% ↺ 14:32
```

- Barra di progresso: finestra di utilizzo di 5 ore
- Colori: verde < 70% → giallo < 90% → rosso ≥ 90%
- `↺ HH:MM`: orario in cui la finestra da 5h si azzera
- Cache: l'ultima percentuale nota rimane visibile tra una sessione e l'altra (niente sfarfallio)

### Requisiti

- Claude Code CLI (qualsiasi versione con supporto `statusLine`)
- Python 3 (`python3` nel PATH)

### Installazione

**1. Copia i file**

```bash
cp statusline.py ~/.claude/statusline.py
cp statusline-command.sh ~/.claude/statusline-command.sh
chmod +x ~/.claude/statusline-command.sh
mkdir -p ~/.claude/daily_tokens
```

**2. Aggiungi a `~/.claude/settings.json`**

Apri (o crea) `~/.claude/settings.json` e aggiungi il blocco `statusLine`:

```json
{
  "statusLine": {
    "type": "command",
    "command": "bash /home/TUO_UTENTE/.claude/statusline-command.sh"
  }
}
```

Sostituisci `TUO_UTENTE` con il tuo username (esegui `echo $USER` per verificarlo).  
Se `settings.json` ha già del contenuto, aggiungi solo la chiave `statusLine` all'oggetto esistente.

**3. Riavvia Claude Code**

Chiudi e riapri Claude Code. La barra di stato in fondo mostrerà l'utilizzo.

### Come funziona

Claude Code chiama il comando `statusLine` ad ogni render, passando un JSON su stdin:

```json
{
  "rate_limits": {
    "five_hour": {
      "used_percentage": 48.2,
      "resets_at": 1746619200
    }
  },
  "model": { "display_name": "claude-sonnet-4-6" },
  "workspace": { "current_dir": "/home/user/project" }
}
```

`statusline.py` legge questi dati, formatta la barra + colori + orario di reset e stampa una riga ANSI.  
Se `rate_limits` non è presente (tra un render e l'altro), legge dal file di cache locale (`~/.claude/daily_tokens/rl_cache.json`) per mantenere il display stabile.

### File

| File | Scopo |
|------|-------|
| `statusline.py` | Script principale — legge il JSON da stdin, stampa la riga ANSI |
| `statusline-command.sh` | Wrapper bash — cattura stdin, chiama python3 |
| `settings-snippet.json` | Snippet da incollare in `~/.claude/settings.json` |

### Problemi comuni

**La barra mostra `[--------] --%`**  
I dati di rate limit non sono ancora arrivati. Usa Claude Code per qualche scambio — dopo il primo messaggio i dati vengono ricevuti e salvati in cache.

**`python3: command not found`**  
Installa Python 3 oppure cambia `python3` in `statusline-command.sh` con il percorso corretto (es. `python3.11`).

**La barra non appare**  
Verifica che `settings.json` sia un JSON valido (`python3 -m json.tool ~/.claude/settings.json`). Controlla che il percorso nel campo `command` corrisponda a dove hai copiato i file.

**Username o hostname errati**  
Lo script usa la variabile `$USER` e `socket.gethostname()`. Entrambi sono standard e funzionano su Linux/macOS/WSL.

### Personalizzazione

Modifica `statusline.py`:

- **Larghezza barra**: cambia `8` in `round(p / 100 * 8)` e `'░' * (8 - filled)`
- **Soglie colore**: cambia `90` / `70` nel blocco `if p >= 90`
- **Formato orario**: cambia `'%H:%M'` in `strftime()`
- **Rimuovi il prefisso user@host**: elimina il primo segmento nella chiamata `print()`

### Licenza

MIT — fai quello che vuoi.
