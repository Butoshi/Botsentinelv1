"""
SENTINEL - DASHBOARD COLLECTE DE DONNEES
Interface visuelle pour la collecte de donnees IA
Style identique au dashboard de trading
"""
from flask import Flask, render_template_string, jsonify, send_file
from flask_cors import CORS
import json
import os
import time

app = Flask(__name__)
CORS(app)

@app.route('/logo.png')
def serve_logo():
    """Sert le logo"""
    return send_file('logo.png', mimetype='image/png')

DATA_FILE = 'bot_data2.json'  # Nouveau fichier propre

def load_data():
    """Charge les donnees du bot de collecte"""
    data = {
        'tokens': [],
        'completed': [],
        'runners': [],
        'flops': [],
        'alerts': [],
        'stats': {
            'total_tokens': 0,
            'total_runners': 0,
            'total_flops': 0,
            'win_rate': 0
        }
    }

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            print(f"[ERROR] Lecture bot_data2.json: {e}")

    return data

DASHBOARD_HTML = '''
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MATRIX // DATA COLLECTOR</title>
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
                repeating-linear-gradient(
                    0deg,
                    transparent,
                    transparent 2px,
                    rgba(0, 255, 65, 0.03) 2px,
                    rgba(0, 255, 65, 0.03) 4px
                );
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
            background: repeating-linear-gradient(
                0deg,
                rgba(0, 0, 0, 0.1),
                rgba(0, 0, 0, 0.1) 1px,
                transparent 1px,
                transparent 2px
            );
            pointer-events: none;
            z-index: 1000;
            opacity: 0.3;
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
            background: linear-gradient(
                90deg,
                transparent 0%,
                rgba(0, 255, 65, 0.03) 50%,
                rgba(0, 255, 65, 0.08) 70%,
                rgba(0, 255, 65, 0.03) 90%,
                transparent 100%
            );
            animation: radar-sweep 4s linear infinite;
        }

        @keyframes radar-sweep {
            0% { left: -50%; }
            100% { left: 100%; }
        }

        /* GLITCH EFFECT ON TITLES */
        .glitch {
            position: relative;
            animation: glitch-skew 4s infinite linear alternate-reverse;
        }

        .glitch::before,
        .glitch::after {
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
            96% { transform: skew(0.5deg); }
            98% { transform: skew(-0.5deg); }
        }

        /* THERMAL/INFRARED EFFECT */
        .thermal {
            position: relative;
            overflow: hidden;
        }

        .thermal::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(
                180deg,
                rgba(255, 0, 100, 0.05) 0%,
                rgba(255, 100, 0, 0.03) 30%,
                rgba(0, 255, 65, 0.05) 60%,
                rgba(0, 100, 255, 0.03) 100%
            );
            pointer-events: none;
            opacity: 0;
            transition: opacity 0.3s;
        }

        .thermal:hover::before {
            opacity: 1;
        }

        .thermal-always::before {
            opacity: 0.5;
            animation: thermal-pulse 3s ease-in-out infinite;
        }

        @keyframes thermal-pulse {
            0%, 100% { opacity: 0.3; }
            50% { opacity: 0.6; }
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
            background: radial-gradient(
                ellipse at center,
                transparent 0%,
                transparent 60%,
                rgba(0, 0, 0, 0.4) 100%
            );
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
            0% {
                transform: translateY(0);
                opacity: 1;
            }
            100% {
                transform: translateY(300vh);
                opacity: 0;
            }
        }

        /* ANIMATED GRADIENT BORDERS */
        .gradient-border {
            position: relative;
            isolation: isolate;
        }

        .gradient-border::before {
            content: '';
            position: absolute;
            top: -3px;
            left: -3px;
            right: -3px;
            bottom: -3px;
            background: linear-gradient(
                45deg,
                var(--matrix),
                var(--cyan),
                var(--matrix-bright),
                var(--matrix),
                var(--cyan)
            );
            background-size: 400% 400%;
            border-radius: 6px;
            z-index: -2;
            animation: gradient-rotate 3s ease infinite;
            filter: blur(2px);
        }

        .gradient-border::after {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(135deg, rgba(0,15,0,0.98) 0%, rgba(0,8,0,0.99) 100%);
            border-radius: 3px;
            z-index: -1;
        }

        @keyframes gradient-rotate {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Glow effect on gradient border hover */
        .gradient-border:hover::before {
            animation: gradient-rotate 1.5s ease infinite;
            filter: blur(4px);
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

        /* Ligne verte DEVANT le logo */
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
            transform: translate(-50%,-2.5px);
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
            0%, 100% {
                transform: translateY(0);
                filter: drop-shadow(0 0 15px var(--matrix-glow)) drop-shadow(0 0 30px rgba(0,255,65,0.3));
            }
            50% {
                transform: translateY(-5px);
                filter: drop-shadow(0 0 25px var(--matrix-glow)) drop-shadow(0 0 50px rgba(0,255,65,0.5)) brightness(1.1);
            }
        }

        .logo-icon:hover img {
            animation: logo-hover 0.3s ease forwards;
        }

        @keyframes logo-hover {
            to { transform: scale(1.15) translateY(-5px); filter: drop-shadow(0 0 30px var(--matrix-glow)) brightness(1.2); }
        }

        @keyframes glitch {
            0%, 90%, 100% { opacity: 1; transform: translate(0); }
            92% { opacity: 0.8; transform: translate(-2px, 1px); }
            94% { opacity: 0.8; transform: translate(2px, -1px); }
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
            grid-template-columns: repeat(4, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }

        @media (max-width: 1200px) {
            .stats-grid { grid-template-columns: repeat(2, 1fr); }
        }

        .stat-card {
            background: linear-gradient(135deg, rgba(0,15,0,0.98) 0%, rgba(0,8,0,0.99) 100%);
            border: 1px solid var(--matrix-dim);
            border-radius: 2px;
            padding: 24px;
            transition: all 0.3s;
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

        .stat-card {
            transition: all 0.3s ease;
        }

        .stat-card.highlight {
            border-color: var(--cyan);
            box-shadow: 0 0 25px rgba(0, 212, 255, 0.3);
        }

        .stat-card.highlight::before {
            background: linear-gradient(90deg, transparent, var(--cyan), transparent);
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
        .stat-value.gold { color: var(--cyan); text-shadow: 0 0 20px rgba(0, 212, 255, 0.5); }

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

        .section:hover::before {
            height: 2px;
            box-shadow: 0 0 15px var(--matrix-glow);
        }

        .section.gold-border {
            border-color: var(--cyan);
            box-shadow: 0 0 30px rgba(0, 212, 255, 0.2);
        }

        .section.gold-border::before {
            background: linear-gradient(90deg, transparent, var(--cyan), transparent);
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

        .section-title.gold {
            color: var(--cyan);
            text-shadow: 0 0 10px rgba(0, 212, 255, 0.5);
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

        .section-badge.green {
            background: rgba(0, 255, 65, 0.15);
            color: var(--matrix-bright);
            border-color: var(--matrix);
        }

        .section-badge.red {
            background: rgba(255, 32, 64, 0.15);
            color: var(--red);
            border-color: var(--red-dim);
        }

        .section-content {
            max-height: 400px;
            overflow-y: auto;
        }

        /* Token Item */
        .token-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 16px 24px;
            border-bottom: 1px solid rgba(0, 255, 65, 0.1);
            transition: all 0.2s;
        }

        .token-item:hover {
            background: rgba(0, 255, 65, 0.05);
            border-left: 2px solid var(--matrix);
        }

        .token-item:last-child {
            border-bottom: none;
        }

        .token-info {
            display: flex;
            align-items: center;
            gap: 15px;
        }

        .token-icon {
            width: 44px;
            height: 44px;
            background: transparent;
            border: 1px solid var(--matrix-dim);
            border-radius: 2px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 700;
            font-size: 12px;
            color: var(--matrix);
            font-family: 'JetBrains Mono', monospace;
        }

        .token-icon.runner {
            border-color: var(--cyan);
            color: var(--cyan);
            box-shadow: 0 0 15px rgba(0, 212, 255, 0.3);
        }

        .token-icon.flop {
            border-color: var(--red-dim);
            color: var(--red);
        }

        .token-details h4 {
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 4px;
            color: var(--white);
            letter-spacing: 1px;
        }

        .token-details span {
            font-size: 11px;
            color: var(--gray-light);
            font-family: 'JetBrains Mono', monospace;
        }

        .token-stats {
            text-align: right;
        }

        .token-mc {
            font-size: 16px;
            font-weight: 700;
            font-family: 'JetBrains Mono', monospace;
            color: var(--matrix);
            text-shadow: 0 0 10px var(--matrix-glow);
        }

        .token-mc.runner { color: var(--cyan); text-shadow: 0 0 10px rgba(0, 212, 255, 0.5); }
        .token-mc.flop { color: var(--red); text-shadow: 0 0 10px rgba(255, 32, 64, 0.3); }

        .token-metrics {
            font-size: 11px;
            color: var(--gray-light);
            margin-top: 4px;
            font-family: 'JetBrains Mono', monospace;
        }

        .token-status {
            font-size: 9px;
            font-weight: 600;
            padding: 5px 12px;
            border-radius: 2px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .token-status.runner {
            background: rgba(0, 212, 255, 0.15);
            color: var(--cyan);
            border: 1px solid var(--cyan);
            box-shadow: 0 0 10px rgba(0, 212, 255, 0.2);
        }

        .token-status.flop {
            background: rgba(255, 32, 64, 0.15);
            color: var(--red);
            border: 1px solid var(--red-dim);
        }

        .token-status.active {
            background: rgba(0, 255, 65, 0.15);
            color: var(--matrix);
            border: 1px solid var(--matrix-dim);
            animation: pulse 2s infinite;
        }

        /* Alert Item */
        .alert-item {
            display: flex;
            gap: 15px;
            padding: 16px 24px;
            border-bottom: 1px solid rgba(0, 255, 65, 0.1);
            transition: all 0.2s;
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
            font-size: 14px;
            flex-shrink: 0;
            border: 1px solid;
        }

        .alert-icon.rocket { background: rgba(0, 255, 65, 0.1); border-color: var(--matrix-dim); color: var(--matrix); }
        .alert-icon.diamond { background: rgba(0, 212, 255, 0.1); border-color: var(--cyan-dim); color: var(--cyan); }
        .alert-icon.momentum { background: rgba(0, 255, 136, 0.1); border-color: var(--matrix); color: var(--matrix-bright); }
        .alert-icon.migration { background: rgba(0, 212, 255, 0.15); border-color: var(--cyan); color: var(--cyan); }
        .alert-icon.strong_runner { background: rgba(0, 212, 255, 0.2); border-color: var(--cyan); color: var(--cyan); }
        .alert-icon.smart_money { background: rgba(138, 0, 255, 0.1); border-color: #8a00ff; color: #aa44ff; }

        .alert-content {
            flex: 1;
        }

        .alert-symbol {
            font-size: 13px;
            font-weight: 600;
            color: var(--matrix);
            letter-spacing: 1px;
        }

        .alert-message {
            font-size: 11px;
            color: var(--gray-light);
            line-height: 1.4;
            margin-top: 4px;
            font-family: 'JetBrains Mono', monospace;
        }

        .alert-time {
            font-size: 10px;
            color: var(--gray-light);
            margin-top: 4px;
            font-family: 'JetBrains Mono', monospace;
        }

        /* Chart */
        .chart-container {
            padding: 24px;
            height: 180px;
            display: flex;
            align-items: flex-end;
            gap: 3px;
            background: rgba(0, 0, 0, 0.3);
        }

        .chart-bar {
            flex: 1;
            border-radius: 1px 1px 0 0;
            min-height: 4px;
            transition: all 0.3s;
            cursor: pointer;
        }

        .chart-bar:hover {
            opacity: 0.8;
            box-shadow: 0 0 10px currentColor;
        }

        .chart-bar.runner {
            background: linear-gradient(180deg, var(--cyan), var(--cyan-dim));
            box-shadow: 0 0 5px rgba(0, 212, 255, 0.3);
        }
        .chart-bar.flop {
            background: linear-gradient(180deg, var(--red), var(--red-dim));
        }

        .chart-stats {
            display: flex;
            gap: 30px;
            padding: 16px 24px;
            border-top: 1px solid rgba(0, 255, 65, 0.1);
        }

        .chart-stat {
            display: flex;
            flex-direction: column;
        }

        .chart-stat-label {
            font-size: 9px;
            color: var(--gray-light);
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .chart-stat-value {
            font-size: 16px;
            font-weight: 600;
            font-family: 'JetBrains Mono', monospace;
        }

        .chart-stat-value.gold { color: var(--cyan); text-shadow: 0 0 10px rgba(0, 212, 255, 0.5); }
        .chart-stat-value.red { color: var(--red); }

        /* Completed Table */
        .completed-header {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
            padding: 14px 24px;
            background: rgba(0, 255, 65, 0.05);
            font-size: 9px;
            font-weight: 600;
            color: var(--matrix-dim);
            text-transform: uppercase;
            letter-spacing: 2px;
            position: sticky;
            top: 0;
            border-bottom: 1px solid var(--matrix-dim);
        }

        .completed-item {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
            padding: 14px 24px;
            border-bottom: 1px solid rgba(0, 255, 65, 0.1);
            font-size: 12px;
            align-items: center;
            font-family: 'JetBrains Mono', monospace;
        }

        .completed-item:hover {
            background: rgba(0, 255, 65, 0.05);
            border-left: 2px solid var(--matrix);
        }

        .completed-symbol {
            font-weight: 600;
            color: var(--matrix);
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
            opacity: 0.2;
            color: var(--matrix);
        }

        .empty-state-text {
            font-size: 11px;
            letter-spacing: 2px;
            text-transform: uppercase;
        }

        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 4px;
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
    </style>
</head>
<body>
    <!-- Effects -->
    <div class="matrix-rain" id="matrix-rain"></div>
    <div class="radar-scan"></div>
    <div class="vignette"></div>

    <!-- Header -->
    <header class="header thermal">
        <div class="logo">
            <span class="logo-text glitch" data-text="SENTINEL">SENTINEL</span>
            <span class="logo-subtitle">DATA_COLLECTOR</span>
        </div>

        <!-- Logo centré sur la ligne -->
        <div class="logo-center">
            <div class="logo-icon"><img src="/logo.png" alt="Logo"></div>
        </div>

        <div class="status-container">
            <div class="status" id="status">
                <div class="status-dot" id="status-dot"></div>
                <span class="status-text" id="status-text">SCANNING...</span>
            </div>
            <span class="last-update" id="last-update">[SYNC: --:--:--]</span>
        </div>
    </header>

    <div class="container">
        <!-- Stats -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">> TOKENS_SCANNED</div>
                <div class="stat-value" id="total-tokens">0</div>
            </div>
            <div class="stat-card highlight thermal gradient-border">
                <div class="stat-label">> RUNNERS_FOUND</div>
                <div class="stat-value gold" id="total-runners">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">> FLOPS_LOGGED</div>
                <div class="stat-value negative" id="total-flops">0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">> SUCCESS_RATE</div>
                <div class="stat-value gold" id="win-rate">0%</div>
                <div class="progress-bar">
                    <div class="progress-fill" id="win-rate-bar" style="width: 0%"></div>
                </div>
            </div>
        </div>

        <!-- Main Grid -->
        <div class="main-grid">
            <!-- Runners -->
            <div class="section gold-border thermal-always gradient-border">
                <div class="section-header">
                    <div class="section-title gold">
                        <div class="section-icon">>_</div>
                        <span class="glitch" data-text="RUNNERS_DETECTED">RUNNERS_DETECTED</span>
                    </div>
                    <span class="section-badge green" id="runners-count">0 found</span>
                </div>
                <div class="section-content" id="runners-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">>_</div>
                        <div class="empty-state-text">awaiting_runners...</div>
                    </div>
                </div>
            </div>

            <!-- Tokens Actifs -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">~/</div>
                        ACTIVE_TRACKING
                    </div>
                    <span class="section-badge" id="active-count">0 live</span>
                </div>
                <div class="section-content" id="active-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">~/</div>
                        <div class="empty-state-text">scanning_network...</div>
                    </div>
                </div>
            </div>

            <!-- Alertes -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">[!]</div>
                        SYSTEM_ALERTS
                    </div>
                    <span class="section-badge" id="alerts-count">0 logs</span>
                </div>
                <div class="section-content" id="alerts-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">[!]</div>
                        <div class="empty-state-text">no_alerts_logged</div>
                    </div>
                </div>
            </div>

            <!-- Distribution Chart -->
            <div class="section">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">[#]</div>
                        DATA_ANALYSIS
                    </div>
                </div>
                <div class="chart-container" id="chart-container">
                    <div class="empty-state" style="width: 100%">
                        <div class="empty-state-icon">%</div>
                        <div class="empty-state-text">Pas assez de donnees</div>
                    </div>
                </div>
                <div class="chart-stats">
                    <div class="chart-stat">
                        <span class="chart-stat-label">> runners</span>
                        <span class="chart-stat-value gold" id="chart-runners">0</span>
                    </div>
                    <div class="chart-stat">
                        <span class="chart-stat-label">> flops</span>
                        <span class="chart-stat-value red" id="chart-flops">0</span>
                    </div>
                    <div class="chart-stat">
                        <span class="chart-stat-label">> ratio</span>
                        <span class="chart-stat-value gold" id="chart-ratio">-</span>
                    </div>
                </div>
            </div>

            <!-- Derniers Tokens Completes -->
            <div class="section full-width">
                <div class="section-header">
                    <div class="section-title">
                        <div class="section-icon">[db]</div>
                        COMPLETED_ANALYSIS
                    </div>
                    <span class="section-badge" id="completed-count">0 entries</span>
                </div>
                <div class="completed-header">
                    <span>TOKEN_ID</span>
                    <span>FINAL_MC</span>
                    <span>TXN_15S</span>
                    <span>BUY_RATIO</span>
                    <span>STATUS</span>
                </div>
                <div class="section-content" id="completed-list">
                    <div class="empty-state">
                        <div class="empty-state-icon">[db]</div>
                        <div class="empty-state-text">no_data_recorded</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        function formatMC(mc) {
            if (mc >= 1000000) return '$' + (mc / 1000000).toFixed(2) + 'M';
            if (mc >= 1000) return '$' + (mc / 1000).toFixed(1) + 'K';
            return '$' + mc.toFixed(0);
        }

        function formatTime(timestamp) {
            if (!timestamp) return '-';
            const date = new Date(timestamp);
            return date.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
        }

        function updateDashboard() {
            fetch('/api/data')
                .then(r => r.json())
                .then(data => {
                    // Stats
                    const stats = data.stats || {};
                    document.getElementById('total-tokens').textContent = stats.total_tokens || 0;
                    document.getElementById('total-runners').textContent = stats.total_runners || 0;
                    document.getElementById('total-flops').textContent = stats.total_flops || 0;

                    const winRate = stats.win_rate || 0;
                    document.getElementById('win-rate').textContent = winRate.toFixed(1) + '%';
                    document.getElementById('win-rate-bar').style.width = Math.min(winRate * 2, 100) + '%';

                    // Status
                    const dot = document.getElementById('status-dot');
                    const txt = document.getElementById('status-text');
                    if (stats.total_tokens > 0) {
                        dot.classList.remove('offline');
                        txt.textContent = 'CONNECTED';
                        txt.style.color = 'var(--matrix)';
                    }
                    const now = new Date();
                    document.getElementById('last-update').textContent = '[SYNC: ' + now.toLocaleTimeString('fr-FR') + ']';

                    // Runners
                    const runners = data.runners || [];
                    document.getElementById('runners-count').textContent = runners.length + ' found';
                    const runnersList = document.getElementById('runners-list');

                    if (runners.length > 0) {
                        runnersList.innerHTML = runners.slice(-15).reverse().map(r => `
                            <div class="token-item">
                                <div class="token-info">
                                    <div class="token-icon runner">${(r.symbol || '?').substring(0, 2).toUpperCase()}</div>
                                    <div class="token-details">
                                        <h4>${r.symbol || 'Unknown'}</h4>
                                        <span>${r.migration_detected ? '[MIGRATED]' : '[RUNNER]'}</span>
                                    </div>
                                </div>
                                <div class="token-stats">
                                    <div class="token-mc runner">${formatMC(r.final_mc || 0)}</div>
                                    <div class="token-metrics">${r['15s'] ? r['15s'].txn + ' txn @ 15s' : '-'}</div>
                                </div>
                            </div>
                        `).join('');
                    } else {
                        runnersList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">>_</div><div class="empty-state-text">awaiting_runners...</div></div>';
                    }

                    // Tokens actifs
                    const active = data.tokens || [];
                    document.getElementById('active-count').textContent = active.length + ' live';
                    const activeList = document.getElementById('active-list');

                    if (active.length > 0) {
                        activeList.innerHTML = active.slice(-10).reverse().map(t => `
                            <div class="token-item">
                                <div class="token-info">
                                    <div class="token-icon">${(t.symbol || '?').substring(0, 2).toUpperCase()}</div>
                                    <div class="token-details">
                                        <h4>${t.symbol || 'Unknown'}</h4>
                                        <span>${t.age_seconds || 0}s // ${t.trade_count || 0} txn</span>
                                    </div>
                                </div>
                                <div class="token-stats">
                                    <div class="token-mc">${formatMC(t.mc_current || t.mc_initial || 0)}</div>
                                    <span class="token-status active">TRACKING</span>
                                </div>
                            </div>
                        `).join('');
                    } else {
                        activeList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">~/</div><div class="empty-state-text">scanning_network...</div></div>';
                    }

                    // Alertes
                    const alerts = data.alerts || [];
                    document.getElementById('alerts-count').textContent = alerts.length + ' logs';
                    const alertsList = document.getElementById('alerts-list');

                    if (alerts.length > 0) {
                        const icons = {
                            'rocket': '!',
                            'diamond': '*',
                            'momentum': '~',
                            'migration': '+',
                            'strong_runner': '*',
                            'smart_money': '$'
                        };
                        const emojis = {
                            'rocket': '!',
                            'diamond': '*',
                            'momentum': '~',
                            'migration': '+',
                            'strong_runner': '*',
                            'smart_money': '$'
                        };

                        alertsList.innerHTML = alerts.slice(-20).reverse().map(a => `
                            <div class="alert-item">
                                <div class="alert-icon ${a.type || 'rocket'}">${emojis[a.type] || '!'}</div>
                                <div class="alert-content">
                                    <div class="alert-symbol">${a.symbol || 'Unknown'}</div>
                                    <div class="alert-message">${a.message || ''}</div>
                                    <div class="alert-time">${formatTime(a.timestamp)}</div>
                                </div>
                            </div>
                        `).join('');
                    } else {
                        alertsList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">[!]</div><div class="empty-state-text">no_alerts_logged</div></div>';
                    }

                    // Chart
                    updateChart(stats.total_runners || 0, stats.total_flops || 0);

                    // Completed
                    const completed = data.completed || [];
                    document.getElementById('completed-count').textContent = completed.length + ' entries';
                    const completedList = document.getElementById('completed-list');

                    if (completed.length > 0) {
                        completedList.innerHTML = completed.slice(-30).reverse().map(t => {
                            const isRunner = t.is_runner || false;
                            const snap15s = t['15s'] || {};
                            return `
                                <div class="completed-item">
                                    <span class="completed-symbol">${t.symbol || 'Unknown'}</span>
                                    <span style="color: ${isRunner ? 'var(--cyan)' : 'var(--red)'}">${formatMC(t.final_mc || 0)}</span>
                                    <span>${snap15s.txn || '-'}</span>
                                    <span>${snap15s.buy_ratio ? (snap15s.buy_ratio * 100).toFixed(1) + '%' : '-'}</span>
                                    <span class="token-status ${isRunner ? 'runner' : 'flop'}">${isRunner ? 'SUCCESS' : 'FAILED'}</span>
                                </div>
                            `;
                        }).join('');
                    } else {
                        completedList.innerHTML = '<div class="empty-state"><div class="empty-state-icon">[db]</div><div class="empty-state-text">no_data_recorded</div></div>';
                    }
                })
                .catch(err => {
                    console.error(err);
                    document.getElementById('status-dot').classList.add('offline');
                    document.getElementById('status-text').textContent = 'DISCONNECTED';
                    document.getElementById('status-text').style.color = 'var(--red)';
                });
        }

        function updateChart(runners, flops) {
            const total = runners + flops;
            if (total < 10) return;

            const container = document.getElementById('chart-container');

            // Create 20 bars representing the ratio
            const bars = [];
            const runnerBars = Math.round((runners / total) * 20);

            for (let i = 0; i < 20; i++) {
                const isRunner = i < runnerBars;
                const height = 20 + Math.random() * 100;
                bars.push(`<div class="chart-bar ${isRunner ? 'runner' : 'flop'}" style="height: ${height}px"></div>`);
            }

            container.innerHTML = bars.join('');

            document.getElementById('chart-runners').textContent = runners;
            document.getElementById('chart-flops').textContent = flops;
            document.getElementById('chart-ratio').textContent = total > 0 ? (runners / total * 100).toFixed(1) + '%' : '-';
        }

        // Actualisation toutes les 2 secondes
        setInterval(updateDashboard, 2000);
        updateDashboard();

        // MATRIX RAIN EFFECT - SENTINEL
        function createMatrixRain() {
            const container = document.getElementById('matrix-rain');
            const chars = 'アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン0123456789';
            const columns = Math.floor(window.innerWidth / 25);

            for (let i = 0; i < columns; i++) {
                const column = document.createElement('div');
                column.className = 'matrix-column';
                column.style.left = (i * 25) + 'px';
                column.style.animationDuration = (Math.random() * 8 + 6) + 's';
                column.style.animationDelay = (Math.random() * 5) + 's';

                // Generate random characters
                let text = '';
                const length = Math.floor(Math.random() * 20) + 10;
                for (let j = 0; j < length; j++) {
                    text += chars[Math.floor(Math.random() * chars.length)] + ' ';
                }
                column.textContent = text;
                container.appendChild(column);
            }
        }

        createMatrixRain();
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

@app.route('/api/stats')
def get_stats():
    data = load_data()
    return jsonify(data.get('stats', {}))

@app.route('/api/runners')
def get_runners():
    data = load_data()
    return jsonify(data.get('runners', []))

@app.route('/api/alerts')
def get_alerts():
    data = load_data()
    return jsonify(data.get('alerts', [])[-20:])

if __name__ == '__main__':
    print()
    print("=" * 60)
    print("  SENTINEL - DASHBOARD COLLECTE IA")
    print("=" * 60)
    print()
    print("  Dashboard: http://localhost:5001")
    print()
    print("  Donnees: bot_data2.json (nouveau fichier)")
    print()
    print("=" * 60)
    print()
    app.run(host='0.0.0.0', port=5003, debug=False, threaded=True)
