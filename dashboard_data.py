"""
Module pour partager les donnees entre le bot et le dashboard
"""
import json
import os
import time
from threading import Lock

DATA_FILE = 'dashboard_data.json'
_lock = Lock()

_data = {
    'positions': [],
    'trades': [],
    'stats': {
        'total_trades': 0,
        'wins': 0,
        'losses': 0,
        'pnl': 0.0,
        'win_rate': 0.0
    },
    'recent_tokens': [],
    'alerts': [],
    'last_update': 0
}

def save_data():
    """Sauvegarde les donnees dans le fichier JSON"""
    with _lock:
        _data['last_update'] = time.time()
        try:
            with open(DATA_FILE, 'w', encoding='utf-8') as f:
                json.dump(_data, f, indent=2)
        except Exception as e:
            print(f"[DASHBOARD] Error saving data: {e}")

def update_positions(positions_dict):
    """Met a jour les positions ouvertes"""
    with _lock:
        _data['positions'] = []
        for mint, pos in positions_dict.items():
            _data['positions'].append({
                'mint': mint,
                'symbol': pos.get('symbol', 'Unknown'),
                'entry_mc': pos.get('entry_mc', 0),
                'current_mc': pos.get('last_mc', pos.get('entry_mc', 0)),
                'entry_time': pos.get('entry_time', 0),
                'reason': pos.get('reason', ''),
                'partial_sold': pos.get('partial_sold', False)
            })
    save_data()

def update_stats(total_trades, wins, losses, pnl):
    """Met a jour les statistiques"""
    with _lock:
        _data['stats'] = {
            'total_trades': total_trades,
            'wins': wins,
            'losses': losses,
            'pnl': pnl,
            'win_rate': (wins / total_trades * 100) if total_trades > 0 else 0
        }
    save_data()

def add_token(symbol, mc, status='analyzing'):
    """Ajoute un token a la liste des tokens recents"""
    with _lock:
        _data['recent_tokens'].insert(0, {
            'symbol': symbol,
            'mc': mc,
            'status': status,
            'time': time.time()
        })
        # Garder seulement les 50 derniers
        _data['recent_tokens'] = _data['recent_tokens'][:50]
    save_data()

def update_token_status(symbol, status):
    """Met a jour le statut d'un token"""
    with _lock:
        for token in _data['recent_tokens']:
            if token['symbol'] == symbol:
                token['status'] = status
                break
    save_data()

def add_trade(symbol, entry_mc, exit_mc, profit, reason):
    """Ajoute un trade a l'historique"""
    with _lock:
        _data['trades'].insert(0, {
            'symbol': symbol,
            'entry_mc': entry_mc,
            'exit_mc': exit_mc,
            'profit': profit,
            'reason': reason,
            'time': time.time()
        })
        # Garder seulement les 100 derniers
        _data['trades'] = _data['trades'][:100]
    save_data()

def add_alert(alert_type, message):
    """Ajoute une alerte"""
    with _lock:
        _data['alerts'].insert(0, {
            'type': alert_type,  # 'whale', 'buy', 'sell'
            'message': message,
            'time': time.time()
        })
        # Garder seulement les 50 dernieres
        _data['alerts'] = _data['alerts'][:50]
    save_data()

def update_position_price(mint, current_mc):
    """Met a jour le prix actuel d'une position"""
    with _lock:
        for pos in _data['positions']:
            if pos['mint'] == mint:
                pos['current_mc'] = current_mc
                break
    save_data()
