import sys, json, os, socket
from datetime import datetime

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}

cwd      = data.get('workspace', {}).get('current_dir', '')
model    = data.get('model', {}).get('display_name', 'Claude')
ctx      = data.get('context_window', {})
used_pct = ctx.get('used_percentage')

user = os.environ.get('USER', os.path.basename(os.path.expanduser('~')))
host = socket.gethostname().split('.')[0]

# Rate limit 5h window
CACHE_FILE = os.path.expanduser('~/.claude/daily_tokens/rl_cache.json')
rl         = data.get('rate_limits', {})
five_h     = rl.get('five_hour', {})
rl_pct     = five_h.get('used_percentage')
resets_at  = five_h.get('resets_at')

if rl_pct is not None:
    try:
        os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
        with open(CACHE_FILE, 'w') as f:
            json.dump({'used_percentage': rl_pct, 'resets_at': resets_at}, f)
    except Exception:
        pass
else:
    try:
        cached = json.load(open(CACHE_FILE))
        rl_pct    = cached.get('used_percentage')
        resets_at = cached.get('resets_at')
    except Exception:
        pass

if rl_pct is not None:
    p = float(rl_pct)
    if p >= 90:
        color = '\033[1;31m'
    elif p >= 70:
        color = '\033[1;33m'
    else:
        color = '\033[1;32m'
    reset_c = '\033[0m'

    filled = round(p / 100 * 8)
    bar    = '█' * filled + '░' * (8 - filled)
    rl_str = f'[{bar}] {color}{p:.0f}%{reset_c}'

    if resets_at:
        try:
            t = datetime.fromtimestamp(int(resets_at)).strftime('%H:%M')
            rl_str += f' \033[2m↺ {t}\033[0m'
        except Exception:
            pass
else:
    rl_str = '[--------] --%'

print(
    f'\033[1;32m{user}@{host}\033[0m:\033[1;34m{cwd}\033[0m'
    f' \033[2m|\033[0m \033[33m{model}\033[0m'
    f' \033[2m|\033[0m \033[36m{rl_str}\033[0m',
    end=''
)
