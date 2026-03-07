import re
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Lire le fichier en mode texte pour extraire les stats
print("=" * 50)
print("   ANALYSE DES DONNEES COLLECTEES")
print("=" * 50)

with open('bot_data2.json', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Extraire les stats depuis la fin du fichier
stats_match = re.search(r'"stats":\s*\{([^}]+)\}', content)
if stats_match:
    stats_text = stats_match.group(1)
    print("\n[STATS] STATISTIQUES GENERALES:")

    total_tokens = re.search(r'"total_tokens":\s*(\d+)', stats_text)
    total_runners = re.search(r'"total_runners":\s*(\d+)', stats_text)
    total_flops = re.search(r'"total_flops":\s*(\d+)', stats_text)
    win_rate = re.search(r'"win_rate":\s*([\d.]+)', stats_text)

    if total_tokens:
        print(f"   Total tokens completes: {total_tokens.group(1)}")
    if total_runners:
        print(f"   Runners (>40K MC): {total_runners.group(1)}")
    if total_flops:
        print(f"   Flops (<40K MC): {total_flops.group(1)}")
    if win_rate:
        print(f"   Win Rate: {float(win_rate.group(1)):.2f}%")

# Compter les migrations
migrations = content.count('"migration_detected": true')
print(f"\n[MIGRATIONS] Total migrations detectees: {migrations}")

# Extraire les derniers tokens avec migration
print("\n[MIGRATION] Tokens qui ont migrate (bonding curve complete):")
migration_pattern = r'"symbol":\s*"([^"]+)"[^}]*"migration_detected":\s*true[^}]*"final_mc":\s*([\d.]+)'
migration_matches = re.findall(migration_pattern, content)
for i, (symbol, final_mc) in enumerate(migration_matches[:20], 1):
    print(f"   {i}. {symbol}: MC final ${float(final_mc):,.0f}")

# Chercher les alertes rocket (tokens performants)
print("\n" + "=" * 50)
print("[ROCKETS] Derniers tokens performants detectes:")
print("=" * 50)

rocket_pattern = r'"type":\s*"rocket"[^}]*"symbol":\s*"([^"]+)"[^}]*"message":\s*"([^"]+)"'
rocket_matches = re.findall(rocket_pattern, content)
for i, (symbol, message) in enumerate(rocket_matches[-15:], 1):
    print(f"   {i}. {symbol}: {message}")

print("\n" + "=" * 50)
print("Analyse terminee!")
print("=" * 50)
