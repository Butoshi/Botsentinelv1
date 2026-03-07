"""
SENTINEL BOT - DASHBOARD WEB
Interface visuelle pour le bot de trading
Style inspire du site Sentinel
"""
from flask import Flask, render_template_string, jsonify, send_file
import json
import os
import time

app = Flask(__name__)

@app.route('/logo.png')
def serve_logo():
    """Sert le logo"""
    return send_file('logo.png', mimetype='image/png')

DATA_FILE = 'dashboard_data.json'
HISTORY_FILE = 'trading_history.json'

def load_trading_history():
    """Charge l'historique des trades depuis trading_history.json"""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                history = json.load(f)
                trades = []
                for t in history.get('trades', []):
                    trades.append({
                        'symbol': t.get('symbol', 'Unknown'),
                        'entry_mc': t.get('entry_mc', 0),
                        'exit_mc': t.get('exit_mc', 0),
                        'profit': (t.get('profit_ratio', 1) - 1),
                        'reason': t.get('exit_reason', ''),
                        'time': time.time()
                    })
                return trades
        except:
            pass
    return []

def load_data():
    """Charge les donnees du bot"""
    data = {
        'positions': [],
        'trades': [],
        'stats': {'total_trades': 0, 'wins': 0, 'losses': 0, 'pnl': 0, 'win_rate': 0},
        'recent_tokens': [],
        'alerts': [],
        'last_update': 0
    }

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except:
            pass

    # Si pas de trades dans dashboard_data, charger depuis trading_history
    if not data.get('trades') or len(data.get('trades', [])) == 0:
        data['trades'] = load_trading_history()

    return data

DASHBOARD_HTML = '''
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SENTINEL - Trading Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600;700&family=Share+Tech+Mono&display=swap" rel="stylesheet">
    <style>
        :root {
            /* MATRIX CYBERPUNK THEME */
            --matrix: #00ff41;
            --matrix-bright: #00ff88;
            --matrix-dim: #00cc33;
            --matrix-glow: rgba(0, 255, 65, 0.5);
            --cyan: #00d4ff;
            --cyan-dim: #0099cc;
            --black: #000000;
            --dark: #020a02;
            --gray-dark: #0a120a;
            --gray: #101810;
            --gray-mid: #1a2a1a;
            --gray-light: #4a6a4a;
            --white: #d0ffd0;
            --green: #00ff41;
            --green-dim: #00cc33;
            --red: #ff2040;
            --red-dim: #cc1833;
            --gold: #00ff88;
            --runner: #00ffff;
            --sentinel: #00ff41;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'JetBrains Mono', 'Courier New', monospace;
            background: var(--black);
            color: var(--white);
            min-height: 100vh;
            line-height: 1.5;
            position: relative;
        }

        /* Matrix Rain Background */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background:
                linear-gradient(180deg, rgba(0,0,0,0.9) 0%, rgba(0,20,0,0.8) 100%),
                repeating-linear-gradient(0deg, transparent, transparent 2px, rgba(0, 255, 65, 0.03) 2px, rgba(0, 255, 65, 0.03) 4px);
            pointer-events: none;
            z-index: -1;
        }

        /* Scanline effect */
        body::after {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: repeating-linear-gradient(0deg, rgba(0, 0, 0, 0.1), rgba(0, 0, 0, 0.1) 1px, transparent 1px, transparent 2px);
            pointer-events: none;
            z-index: 1000;
            opacity: 0.3;
        }

        /* MATRIX RAIN EFFECT */
        .matrix-rain {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
            overflow: hidden;
            opacity: 0.25;
        }

        .matrix-column {
            position: absolute;
            top: -100%;
            font-family: 'JetBrains Mono', monospace;
            font-size: 14px;
            color: var(--matrix);
            text-shadow: 0 0 10px var(--matrix-glow);
            writing-mode: vertical-rl;
            white-space: nowrap;
            animation: matrix-fall linear infinite;
        }

        @keyframes matrix-fall {
            0% { transform: translateY(0); opacity: 1; }
            100% { transform: translateY(300vh); opacity: 0; }
        }

        /* RADAR SCAN EFFECT */
        .radar-scan {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 999;
            overflow: hidden;
        }

        .radar-scan::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 50%;
            height: 100%;
            background: linear-gradient(90deg, transparent 0%, rgba(0, 255, 65, 0.03) 50%, rgba(0, 255, 65, 0.08) 70%, rgba(0, 255, 65, 0.03) 90%, transparent 100%);
            animation: radar-sweep 4s linear infinite;
        }

        @keyframes radar-sweep {
            0% { left: -50%; }
            100% { left: 100%; }
        }

        /* VIGNETTE EFFECT */
        .vignette {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 998;
            background: radial-gradient(ellipse at center, transparent 0%, transparent 60%, rgba(0, 0, 0, 0.4) 100%);
        }

        /* GLITCH EFFECT */
        .glitch {
            position: relative;
            animation: glitch-skew 4s infinite linear alternate-reverse;
        }

        .glitch::before, .glitch::after {
            content: attr(data-text);
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
        }

        .glitch::before {
            color: var(--cyan);
            animation: glitch-effect 3s infinite linear alternate-reverse;
            clip-path: polygon(0 0, 100% 0, 100% 35%, 0 35%);
            transform: translate(-2px, -1px);
            opacity: 0.8;
        }

        .glitch::after {
            color: var(--red);
            animation: glitch-effect 2s infinite linear alternate-reverse;
            clip-path: polygon(0 65%, 100% 65%, 100% 100%, 0 100%);
            transform: translate(2px, 1px);
            opacity: 0.8;
        }

        @keyframes glitch-effect {
            0%, 90%, 100% { transform: translate(0); }
            92% { transform: translate(-3px, 1px); }
            94% { transform: translate(3px, -1px); }
            96% { transform: translate(-2px, -1px); }
            98% { transform: translate(2px, 1px); }
        }

        @keyframes glitch-skew {
            0%, 90%, 100% { transform: skew(0deg); }
            92% { transform: skew(1deg); }
            94% { transform: skew(-1deg); }
        }

        /* Header */
        .header {
            background: linear-gradient(180deg, rgba(2,10,2,0.99) 0%, rgba(0,12,0,0.98) 100%);
            border-bottom: none;
            padding: 20px 40px;
            padding-bottom: 25px;
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            box-shadow: 0 0 30px rgba(0, 255, 65, 0.2);
            position: relative;
            z-index: 10;
        }

        /* Ligne verte */
        .header::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 12px;
            background: var(--matrix);
            box-shadow: 0 0 15px var(--matrix-glow);
            z-index: 200;
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 15px;
        }

        .logo-center {
            position: absolute;
            left: 50%;
            bottom: 0;
            transform: translate(-50%, -2.5px);
            z-index: 150;
        }

        .logo-icon {
            width: 120px;
            height: 120px;
            background: transparent;
            border: none;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: visible;
            position: relative;
        }

        .logo-icon img {
            width: 100%;
            height: 100%;
            object-fit: contain;
            filter: drop-shadow(0 0 15px var(--matrix-glow)) drop-shadow(0 0 30px rgba(0,255,65,0.3));
            animation: logo-float 3s ease-in-out infinite;
            position: relative;
            z-index: 1;
        }

        @keyframes logo-float {
            0%, 100% { transform: translateY(0); filter: drop-shadow(0 0 15px var(--matrix-glow)) drop-shadow(0 0 30px rgba(0,255,65,0.3)); }
            50% { transform: translateY(-5px); filter: drop-shadow(0 0 25px var(--matrix-glow)) drop-shadow(0 0 50px rgba(0,255,65,0.5)) brightness(1.1); }
        }

        .logo-text {
            font-size: 24px;
            font-weight: 700;
            color: var(--matrix);
            text-shadow: 0 0 20px var(--matrix-glow), 0 0 40px var(--matrix-glow);
            letter-spacing: 4px;
        }

        .logo-subtitle {
            font-size: 11px;
            color: var(--cyan);
            margin-left: 15px;
            padding: 4px 12px;
            background: rgba(0, 212, 255, 0.1);
            border-radius: 2px;
            border: 1px solid var(--cyan);
            text-shadow: 0 0 10px var(--cyan);
            letter-spacing: 2px;
        }

        .status-container {
            display: flex;
            align-items: center;
            gap: 20px;
        }

        .status {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px 20px;
            background: rgba(0, 255, 65, 0.05);
            border: 1px solid var(--matrix-dim);
            border-radius: 2px;
        }

        .status-dot {
            width: 10px;
            height: 10px;
            border-radius: 0;
            background: var(--matrix);
            animation: pulse 1.5s infinite;
            box-shadow: 0 0 10px var(--matrix-glow);
        }

        .status-dot.offline {
            background: var(--red);
            box-shadow: 0 0 10px rgba(255, 32, 64, 0.5);
            animation: none;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; box-shadow: 0 0 15px var(--matrix-glow); }
            50% { opacity: 0.3; box-shadow: 0 0 5px var(--matrix-glow); }
        }

        .status-text {
            font-size: 12px;
            color: var(--matrix);
            font-weight: 500;
            letter-spacing: 2px;
            text-shadow: 0 0 10px var(--matrix-glow);
        }

        .last-update {
            font-size: 11px;
            color: var(--gray-light);
            font-family: 'JetBrains Mono', monospace;
        }

        /* Container */
        .container {
            max-width: 1600px;
            margin: 0 auto;
            padding: 30px;
            padding-top: 40px;
            position: relative;
            z-index: 10;
        }

        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }

        @media (max-width: 1200px) {
            .stats-grid { grid-template-columns: repeat(3, 1fr); }
        }

        @media (max-width: 768px) {
            .stats-grid { grid-template-columns: repeat(2, 1fr); }
        }

        .stat-card {
            background: linear-gradient(135deg, rgba(0,15,0,0.98) 0%, rgba(0,8,0,0.99) 100%);
            border: 1px solid var(--matrix-dim);
            border-radius: 2px;
            padding: 24px;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }

        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, var(--matrix), transparent);
        }

        .stat-card:hover {
            border-color: var(--matrix);
            box-shadow: 0 0 30px rgba(0, 255, 65, 0.4), 0 0 60px rgba(0, 255, 65, 0.2);
            transform: translateY(-5px) scale(1.02);
            background: linear-gradient(135deg, rgba(0,40,0,0.9) 0%, rgba(0,20,0,0.95) 100%);
        }

        .stat-label {
            font-size: 10px;
            font-weight: 500;
            color: var(--gray-light);
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 10px;
        }

        .stat-value {
            font-size: 32px;
            font-weight: 700;
            color: var(--matrix);
            font-family: 'JetBrains Mono', monospace;
            text-shadow: 0 0 20px var(--matrix-glow);
        }

        .stat-value.positive { color: var(--matrix-bright); text-shadow: 0 0 20px rgba(0, 255, 136, 0.5); }
        .stat-value.negative { color: var(--red); text-shadow: 0 0 20px rgba(255, 32, 64, 0.5); }

        /* Progress Bar */
        .progress-bar {
            height: 3px;
            background: var(--gray-mid);
            border-radius: 0;
            margin-top: 12px;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--matrix-dim), var(--matrix), var(--matrix-bright));
            border-radius: 0;
            transition: width 0.5s;
            box-shadow: 0 0 10px var(--matrix-glow);
        }

        /* Main Grid */
        .main-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 25px;
        }

        @media (max-width: 1024px) {
            .main-grid { grid-template-columns: 1fr; }
        }

        .full-width {
            grid-column: span 2;
        }

        @media (max-width: 1024px) {
            .full-width { grid-column: span 1; }
        }

        /* Section */
        .section {
            background: linear-gradient(180deg, rgba(0,12,0,0.97) 0%, rgba(0,6,0,0.99) 100%);
            border: 1px solid var(--matrix-dim);
            border-radius: 2px;
            overflow: hidden;
            position: relative;
            transition: all 0.4s ease;
        }

        .section::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, var(--matrix), transparent);
        }

        .section:hover {
            border-color: var(--matrix);
            box-shadow: 0 0 40px rgba(0, 255, 65, 0.3), inset 0 0 30px rgba(0, 255, 65, 0.05);
            transform: scale(1.01);
        }

        .section-header {
            padding: 20px 24px;
            border-bottom: 1px solid var(--gray-mid);
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: rgba(0, 255, 65, 0.02);
        }

        .section-title {
            font-size: 13px;
            font-weight: 600;
            color: var(--matrix);
            display: flex;
            align-items: center;
            gap: 12px;
            letter-spacing: 2px;
            text-shadow: 0 0 10px var(--matrix-glow);
        }

        .section-icon {
            width: 32px;
            height: 32px;
            background: transparent;
            border: 1px solid var(--matrix-dim);
            border-radius: 2px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 14px;
            color: var(--matrix);
        }

        .section-badge {
            font-size: 10px;
            padding: 6px 12px;
            background: rgba(0, 255, 65, 0.1);
            border-radius: 2px;
            color: var(--matrix);
            font-weight: 500;
            letter-spacing: 1px;
            border: 1px solid var(--matrix-dim);
        }

        .section-content {
            max-height: 400px;
            overflow-y: auto;
        }

        /* Position Item */
        .position-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 18px 24px;
            border-bottom: 1px solid var(--gray-mid);
            transition: all 0.3s ease;
            position: relative;
        }

        .position-item::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 2px;
            background: var(--matrix);
            opacity: 0;
            transition: opacity 0.3s;
        }

        .position-item:hover {
            background: rgba(0, 255, 65, 0.05);
            box-shadow: inset 0 0 20px rgba(0, 255, 65, 0.1);
        }

        .position-item:hover::before {
            opacity: 1;
        }

        .position-item:last-child {
            border-bottom: none;
        }

        .position-info {
            display: flex;
            align-items: center;
            gap: 15px;
        }

        .position-icon {
            width: 44px;
            height: 44px;
            background: linear-gradient(135deg, var(--matrix-dim), var(--matrix));
            border-radius: 2px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 14px;
            color: var(--black);
            box-shadow: 0 0 15px var(--matrix-glow);
        }

        .position-details h4 {
            font-size: 15px;
            font-weight: 600;
            margin-bottom: 4px;
            color: var(--matrix);
            text-shadow: 0 0 10px var(--matrix-glow);
        }

        .position-details span {
            font-size: 12px;
            color: var(--gray-light);
        }

        .position-stats {
            text-align: right;
        }

        .position-profit {
            font-size: 18px;
            font-weight: 700;
            font-family: 'JetBrains Mono', monospace;
        }

        .position-profit.positive { color: var(--matrix-bright); text-shadow: 0 0 15px rgba(0, 255, 136, 0.5); }
        .position-profit.negative { color: var(--red); text-shadow: 0 0 15px rgba(255, 32, 64, 0.5); }

        .position-mc {
            font-size: 12px;
            color: var(--gray-light);
            margin-top: 4px;
        }

        /* Token Item */
        .token-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 14px 24px;
            border-bottom: 1px solid var(--gray-mid);
            transition: all 0.3s ease;
        }

        .token-item:hover {
            background: rgba(0, 255, 65, 0.05);
        }

        .token-item:last-child {
            border-bottom: none;
        }

        .token-info {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .token-symbol {
            font-weight: 600;
            font-size: 14px;
            color: var(--matrix);
        }

        .token-mc {
            font-size: 12px;
            color: var(--cyan);
            font-family: 'JetBrains Mono', monospace;
            text-shadow: 0 0 5px rgba(0, 212, 255, 0.3);
        }

        .token-status {
            font-size: 11px;
            font-weight: 600;
            padding: 5px 12px;
            border-radius: 2px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .token-status.analyzing {
            background: rgba(0, 255, 65, 0.1);
            color: var(--matrix);
            border: 1px solid var(--matrix-dim);
            animation: pulse 2s infinite;
        }

        .token-status.buy {
            background: rgba(0, 255, 136, 0.15);
            color: var(--matrix-bright);
            border: 1px solid var(--matrix-bright);
            box-shadow: 0 0 10px rgba(0, 255, 136, 0.3);
        }

        .token-status.skip {
            background: rgba(255, 32, 64, 0.15);
            color: var(--red);
            border: 1px solid var(--red);
        }

        /* Alert Item */
        .alert-item {
            display: flex;
            gap: 15px;
            padding: 16px 24px;
            border-bottom: 1px solid var(--gray-mid);
            transition: all 0.3s ease;
        }

        .alert-item:hover {
            background: rgba(0, 255, 65, 0.03);
        }

        .alert-item:last-child {
            border-bottom: none;
        }

        .alert-icon {
            width: 36px;
            height: 36px;
            border-radius: 2px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            flex-shrink: 0;
            border: 1px solid;
        }

        .alert-icon.whale {
            background: rgba(0, 255, 136, 0.1);
            border-color: var(--matrix-bright);
            color: var(--matrix-bright);
        }
        .alert-icon.buy {
            background: rgba(0, 255, 65, 0.1);
            border-color: var(--matrix);
            color: var(--matrix);
        }
        .alert-icon.sell {
            background: rgba(255, 32, 64, 0.1);
            border-color: var(--red);
            color: var(--red);
        }

        .alert-content {
            flex: 1;
        }

        .alert-message {
            font-size: 13px;
            color: var(--white);
            line-height: 1.4;
        }

        .alert-time {
            font-size: 11px;
            color: var(--cyan-dim);
            margin-top: 4px;
            font-family: 'JetBrains Mono', monospace;
        }

        /* Trade Table */
        .trade-header {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1.5fr;
            padding: 14px 24px;
            background: rgba(0, 255, 65, 0.05);
            font-size: 11px;
            font-weight: 600;
            color: var(--matrix);
            text-transform: uppercase;
            letter-spacing: 2px;
            position: sticky;
            top: 0;
            border-bottom: 1px solid var(--matrix-dim);
            text-shadow: 0 0 10px var(--matrix-glow);
        }

        .trade-item {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1.5fr;
            padding: 16px 24px;
            border-bottom: 1px solid var(--gray-mid);
            font-size: 13px;
            align-items: center;
            transition: all 0.3s ease;
        }

        .trade-item:hover {
            background: rgba(0, 255, 65, 0.05);
            box-shadow: inset 0 0 20px rgba(0, 255, 65, 0.1);
        }

        .trade-symbol {
            font-weight: 600;
            color: var(--matrix);
        }

        .trade-profit {
            font-weight: 700;
            font-family: 'JetBrains Mono', monospace;
        }

        .trade-profit.positive { color: var(--matrix-bright); text-shadow: 0 0 10px rgba(0, 255, 136, 0.5); }
        .trade-profit.negative { color: var(--red); text-shadow: 0 0 10px rgba(255, 32, 64, 0.5); }

        .trade-reason {
            color: var(--cyan-dim);
            font-size: 11px;
            letter-spacing: 1px;
        }

        /* Chart */
        .chart-container {
            padding: 24px;
            height: 180px;
            display: flex;
            align-items: flex-end;
            gap: 6px;
        }

        .chart-bar {
            flex: 1;
            border-radius: 4px 4px 0 0;
            min-height: 4px;
            transition: all 0.3s;
            cursor: pointer;
        }

        .chart-bar:hover {
            opacity: 0.7;
        }

        .chart-bar.positive {
            background: linear-gradient(180deg, var(--matrix-bright), var(--matrix));
            box-shadow: 0 0 10px var(--matrix-glow);
        }
        .chart-bar.negative {
            background: linear-gradient(180deg, var(--red), var(--red-dim));
            box-shadow: 0 0 10px rgba(255, 32, 64, 0.5);
        }

        .chart-stats {
            display: flex;
            gap: 30px;
            padding: 16px 24px;
            border-top: 1px solid var(--gray-mid);
            background: rgba(0, 255, 65, 0.02);
        }

        .chart-stat {
            display: flex;
            flex-direction: column;
        }

        .chart-stat-label {
            font-size: 11px;
            color: var(--gray-light);
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .chart-stat-value {
            font-size: 16px;
            font-weight: 600;
            font-family: 'JetBrains Mono', monospace;
        }

        .chart-stat-value.positive { color: var(--matrix-bright); text-shadow: 0 0 10px rgba(0, 255, 136, 0.5); }
        .chart-stat-value.negative { color: var(--red); text-shadow: 0 0 10px rgba(255, 32, 64, 0.5); }

        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
        }

        ::-webkit-scrollbar-track {
            background: var(--dark);
        }

        ::-webkit-scrollbar-thumb {
            background: var(--matrix-dim);
            border-radius: 0;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: var(--matrix);
            box-shadow: 0 0 10px var(--matrix-glow);
        }

        /* Empty State */
        .empty-state {
            padding: 50px 24px;
            text-align: center;
            color: var(--gray-light);
        }

        .empty-state-icon {
            font-size: 36px;
            margin-bottom: 15px;
            opacity: 0.3;
            color: var(--matrix-dim);
        }

        .empty-state-text {
            font-size: 14px;
            color: var(--gray-light);
            letter-spacing: 1px;
        }
    </style>
</head>
<body>
    <!-- Matrix Effects -->
    <div class="matrix-rain" id="matrix-rain"></div>
    <div class="radar-scan"></div>
    <div class="vignette"></div>

    <!-- Header -->
    <header class="header">
        <div class="logo">
            <span class="logo-text glitch" data-text="SENTINEL">SENTINEL</span>
            <span class="logo-subtitle">TRADING BOT</span>
        </div>
        <!-- Logo Center -->
        <div class="logo-center">
            <div class="logo-icon">
                <img src="/logo.png" alt="Sentinel">
            </div>
        </div>
        <div class="status-container">
            <div class="status" id="status">
                <div class="status-dot" id="status-dot"></div>
                <span class="status-text" id="status-text">CONNECTED</span>
            </div>
            <span class="last-update" id="last-update">-</span>
        </div>
    </header>

    <div class="container">
        <!-- Stats -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Total Trades</div>
                <div class="stat-value" id="total-trades">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Win Rate</div>
                <div class="stat-value" id="win-rate">0%</div>
                <div class="progress-bar">
                    <div class="progress-fill" id="win-rate-bar" style="width: 0%"></div>
                </div>
            </div>
            <div class="stat-card">
                <div class="stat-label">PNL (SOL)</div>
                <div class="stat-value" id="pnl">0.0000</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Open Positions</div>
                <div class="stat-value" id="open-positions">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Wins / Losses</div>
                <div class="stat-value">
                    <span id="wins" style="color: var(--green)">0</span>
                    <span style="color: var(--gray-light)"> / </span>
                    <span id="losses" style="color: var(--red)">0</span>
                </div>
            </div>
        </div>

        <!-- Main Grid -->
        <div class="main-grid">
            <!-- Positions -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">$</div>
                        OPEN POSITIONS
                    </div>
                    <span class="section-badge" id="positions-count">0 active</span>
                </div>
                <div class="section-content" id="positions-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">$</div>
                        <div class="empty-state-text">No open positions</div>
                    </div>
                </div>
            </div>

            <!-- Tokens -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">*</div>
                        RECENT TOKENS
                    </div>
                    <span class="section-badge" id="tokens-count">0 analyzed</span>
                </div>
                <div class="section-content" id="tokens-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">*</div>
                        <div class="empty-state-text">Waiting for tokens...</div>
                    </div>
                </div>
            </div>

            <!-- Alerts -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">!</div>
                        ALERTS
                    </div>
                    <span class="section-badge" id="alerts-count">0 alerts</span>
                </div>
                <div class="section-content" id="alerts-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">!</div>
                        <div class="empty-state-text">No alerts</div>
                    </div>
                </div>
            </div>

            <!-- Chart -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">%</div>
                        PERFORMANCE
                    </div>
                </div>
                <div class="chart-container" id="chart-container">
                    <div class="empty-state" style="width: 100%">
                        <div class="empty-state-icon">%</div>
                        <div class="empty-state-text">Not enough data</div>
                    </div>
                </div>
                <div class="chart-stats">
                    <div class="chart-stat">
                        <span class="chart-stat-label">Best</span>
                        <span class="chart-stat-value positive" id="best-trade">-</span>
                    </div>
                    <div class="chart-stat">
                        <span class="chart-stat-label">Worst</span>
                        <span class="chart-stat-value negative" id="worst-trade">-</span>
                    </div>
                    <div class="chart-stat">
                        <span class="chart-stat-label">Average</span>
                        <span class="chart-stat-value" id="avg-trade">-</span>
                    </div>
                </div>
            </div>

            <!-- Trade History -->
            <div class="section full-width">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">#</div>
                        TRADE HISTORY
                    </div>
                    <span class="section-badge" id="trades-count">0 trades</span>
                </div>
                <div class="trade-header">
                    <span>Token</span>
                    <span>Entry MC</span>
                    <span>Exit MC</span>
                    <span>Profit</span>
                    <span>Reason</span>
                </div>
                <div class="section-content" id="trades-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">#</div>
                        <div class="empty-state-text">No trades recorded</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        function formatTime(ts) {
            if (!ts) return '';
            return new Date(ts * 1000).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
        }

        function formatTimeAgo(ts) {
            if (!ts) return '';
            const s = Math.floor(Date.now() / 1000 - ts);
            if (s < 60) return s + 's ago';
            if (s < 3600) return Math.floor(s / 60) + 'min ago';
            return Math.floor(s / 3600) + 'h ago';
        }

        function formatMC(mc) {
            if (mc >= 1000000) return '$' + (mc / 1000000).toFixed(2) + 'M';
            if (mc >= 1000) return '$' + (mc / 1000).toFixed(1) + 'K';
            return '$' + mc.toFixed(0);
        }

        function updateDashboard() {
            fetch('/api/data')
                .then(r => r.json())
                .then(data => {
                    // Status
                    const timeSince = Date.now() / 1000 - (data.last_update || 0);
                    const dot = document.getElementById('status-dot');
                    const txt = document.getElementById('status-text');

                    if (timeSince > 30) {
                        dot.classList.add('offline');
                        txt.textContent = 'OFFLINE';
                    } else {
                        dot.classList.remove('offline');
                        txt.textContent = 'CONNECTED';
                    }

                    if (data.last_update) {
                        document.getElementById('last-update').textContent = 'Last update: ' + formatTime(data.last_update);
                    }

                    // Stats
                    const stats = data.stats || {};
                    document.getElementById('total-trades').textContent = stats.total_trades || 0;

                    const wr = stats.win_rate || 0;
                    document.getElementById('win-rate').textContent = wr.toFixed(1) + '%';
                    document.getElementById('win-rate-bar').style.width = wr + '%';

                    const pnlEl = document.getElementById('pnl');
                    const pnl = stats.pnl || 0;
                    pnlEl.textContent = (pnl >= 0 ? '+' : '') + pnl.toFixed(4);
                    pnlEl.className = 'stat-value ' + (pnl >= 0 ? 'positive' : 'negative');

                    document.getElementById('open-positions').textContent = (data.positions || []).length;
                    document.getElementById('wins').textContent = stats.wins || 0;
                    document.getElementById('losses').textContent = stats.losses || 0;

                    // Positions
                    const pos = data.positions || [];
                    document.getElementById('positions-count').textContent = pos.length + ' active';
                    const posList = document.getElementById('positions-list');

                    if (pos.length > 0) {
                        posList.innerHTML = pos.map(p => {
                            const profit = ((p.current_mc / p.entry_mc) - 1) * 100;
                            const cls = profit >= 0 ? 'positive' : 'negative';
                            return `
                                <div class="position-item">
                                    <div class="position-info">
                                        <div class="position-icon">${(p.symbol || '?').substring(0, 2).toUpperCase()}</div>
                                        <div class="position-details">
                                            <h4>${p.symbol || 'Unknown'}</h4>
                                            <span>${p.partial_sold ? 'Partial sold' : 'Holding'} - ${formatTimeAgo(p.entry_time)}</span>
                                        </div>
                                    </div>
                                    <div class="position-stats">
                                        <div class="position-profit ${cls}">${profit >= 0 ? '+' : ''}${profit.toFixed(1)}%</div>
                                        <div class="position-mc">${formatMC(p.entry_mc)} -> ${formatMC(p.current_mc)}</div>
                                    </div>
                                </div>
                            `;
                        }).join('');
                    } else {
                        posList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">$</div><div class="empty-state-text">No open positions</div></div>';
                    }

                    // Tokens
                    const tokens = data.recent_tokens || [];
                    document.getElementById('tokens-count').textContent = tokens.length + ' analyzed';
                    const tokList = document.getElementById('tokens-list');

                    if (tokens.length > 0) {
                        tokList.innerHTML = tokens.slice(0, 20).map(t => `
                            <div class="token-item">
                                <div class="token-info">
                                    <span class="token-symbol">${t.symbol || 'Unknown'}</span>
                                    <span class="token-mc">${formatMC(t.mc)}</span>
                                </div>
                                <span class="token-status ${t.status || 'analyzing'}">${(t.status || 'analyzing').toUpperCase()}</span>
                            </div>
                        `).join('');
                    } else {
                        tokList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">*</div><div class="empty-state-text">Waiting for tokens...</div></div>';
                    }

                    // Alerts
                    const alerts = data.alerts || [];
                    document.getElementById('alerts-count').textContent = alerts.length + ' alerts';
                    const alertList = document.getElementById('alerts-list');

                    if (alerts.length > 0) {
                        const icons = { whale: '~', buy: '+', sell: '-' };
                        alertList.innerHTML = alerts.slice(0, 15).map(a => `
                            <div class="alert-item">
                                <div class="alert-icon ${a.type || 'whale'}">${icons[a.type] || '!'}</div>
                                <div class="alert-content">
                                    <div class="alert-message">${a.message || ''}</div>
                                    <div class="alert-time">${formatTimeAgo(a.time)}</div>
                                </div>
                            </div>
                        `).join('');
                    } else {
                        alertList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">!</div><div class="empty-state-text">No alerts</div></div>';
                    }

                    // Trades
                    const trades = data.trades || [];
                    document.getElementById('trades-count').textContent = trades.length + ' trades';
                    const tradeList = document.getElementById('trades-list');

                    if (trades.length > 0) {
                        tradeList.innerHTML = trades.slice(0, 30).map(t => {
                            const p = (t.profit || 0) * 100;
                            return `
                                <div class="trade-item">
                                    <span class="trade-symbol">${t.symbol || 'Unknown'}</span>
                                    <span>${formatMC(t.entry_mc)}</span>
                                    <span>${formatMC(t.exit_mc)}</span>
                                    <span class="trade-profit ${p >= 0 ? 'positive' : 'negative'}">${p >= 0 ? '+' : ''}${p.toFixed(1)}%</span>
                                    <span class="trade-reason">${t.reason || '-'}</span>
                                </div>
                            `;
                        }).join('');

                        updateChart(trades.slice(0, 20));
                    } else {
                        tradeList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">#</div><div class="empty-state-text">No trades recorded</div></div>';
                    }
                })
                .catch(err => {
                    console.error(err);
                    document.getElementById('status-dot').classList.add('offline');
                    document.getElementById('status-text').textContent = 'ERROR';
                });
        }

        function updateChart(trades) {
            if (!trades || trades.length < 2) return;

            const container = document.getElementById('chart-container');
            const profits = trades.map(t => (t.profit || 0) * 100).reverse();
            const maxAbs = Math.max(...profits.map(Math.abs), 10);

            container.innerHTML = profits.map((p, i) => {
                const h = Math.abs(p) / maxAbs * 130;
                return `<div class="chart-bar ${p >= 0 ? 'positive' : 'negative'}" style="height: ${Math.max(h, 4)}px" title="Trade ${i + 1}: ${p.toFixed(1)}%"></div>`;
            }).join('');

            const best = Math.max(...profits);
            const worst = Math.min(...profits);
            const avg = profits.reduce((a, b) => a + b, 0) / profits.length;

            document.getElementById('best-trade').textContent = '+' + best.toFixed(1) + '%';
            document.getElementById('worst-trade').textContent = worst.toFixed(1) + '%';

            const avgEl = document.getElementById('avg-trade');
            avgEl.textContent = (avg >= 0 ? '+' : '') + avg.toFixed(1) + '%';
            avgEl.className = 'chart-stat-value ' + (avg >= 0 ? 'positive' : 'negative');
        }

        setInterval(updateDashboard, 2000);
        updateDashboard();

        // Matrix Rain Effect
        function createMatrixRain() {
            const container = document.getElementById('matrix-rain');
            if (!container) return;

            const chars = 'アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン0123456789';
            const columnCount = Math.floor(window.innerWidth / 25);

            for (let i = 0; i < columnCount; i++) {
                const column = document.createElement('div');
                column.className = 'matrix-column';
                column.style.left = (i * 25 + Math.random() * 10) + 'px';
                column.style.animationDuration = (8 + Math.random() * 12) + 's';
                column.style.animationDelay = (Math.random() * 10) + 's';
                column.style.fontSize = (12 + Math.random() * 6) + 'px';
                column.style.opacity = (0.3 + Math.random() * 0.5);

                let text = '';
                const length = 15 + Math.floor(Math.random() * 20);
                for (let j = 0; j < length; j++) {
                    text += chars[Math.floor(Math.random() * chars.length)] + ' ';
                }
                column.textContent = text;
                container.appendChild(column);
            }
        }

        createMatrixRain();

        // Recreate on resize
        let resizeTimeout;
        window.addEventListener('resize', () => {
            clearTimeout(resizeTimeout);
            resizeTimeout = setTimeout(() => {
                const container = document.getElementById('matrix-rain');
                if (container) {
                    container.innerHTML = '';
                    createMatrixRain();
                }
            }, 300);
        });
    </script>
</body>
</html>
'''

@app.route('/')
def dashboard():
    return render_template_string(DASHBOARD_HTML)

@app.route('/api/data')
def get_data():
    return jsonify(load_data())

def run_dashboard():
    print()
    print("=" * 60)
    print("  SENTINEL - TRADING DASHBOARD")
    print("=" * 60)
    print()
    print("  Dashboard: http://localhost:5000")
    print()
    print("=" * 60)
    print()
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)

if __name__ == '__main__':
    run_dashboard()
