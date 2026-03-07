import re
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

print("=" * 60)
print("   TOKENS QUI ONT MIGRE (Bonding Curve Complete)")
print("=" * 60)

with open('bot_data2.json', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

# Trouver tous les tokens avec migration_detected: true
# Pattern: {"mint": "...", "symbol": "...", ... "migration_detected": true, ...}
# On cherche symbol avant migration_detected

migrations = []
# Split by objects in the completed array
pattern = r'\{\s*"mint":\s*"([^"]+)",\s*"symbol":\s*"([^"]+)"[^}]*?"final_mc":\s*([\d.]+)[^}]*?"migration_detected":\s*true'
matches = re.findall(pattern, content, re.DOTALL)

print(f"\nNombre de tokens avec migration detectee: {len(matches)}")
print("\n" + "-" * 60)

# Trier par final_mc decroissant
sorted_matches = sorted(matches, key=lambda x: float(x[2]), reverse=True)

print("\nTOP 30 MIGRATIONS (par MC final):\n")
for i, (mint, symbol, final_mc) in enumerate(sorted_matches[:30], 1):
    final = float(final_mc)
    print(f"   {i:2}. {symbol:25} | Final: ${final:>12,.0f}")

print("\n" + "=" * 60)

# Aussi montrer les runners (tokens > 40K)
print("\n[RUNNERS] TOP 20 (MC > 40K)")
print("-" * 60)

runner_pattern = r'\{\s*"mint":\s*"([^"]+)",\s*"symbol":\s*"([^"]+)"[^}]*?"final_mc":\s*([\d.]+)[^}]*?"is_runner":\s*true'
runner_matches = re.findall(runner_pattern, content, re.DOTALL)

sorted_runners = sorted(runner_matches, key=lambda x: float(x[2]), reverse=True)

for i, (mint, symbol, final_mc) in enumerate(sorted_runners[:20], 1):
    final = float(final_mc)
    # Check if also migrated
    migrated = "[MIGRE]" if any(m[0] == mint for m in matches) else ""
    print(f"   {i:2}. {symbol:25} | ${final:>12,.0f} {migrated}")

print("\n" + "=" * 60)
print("Analyse terminee!")
print("=" * 60)
