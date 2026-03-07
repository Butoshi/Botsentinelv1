"""
Cache de prix en temps réel via WebSocket PumpPortal
Remplace les appels HTTP qui causaient des erreurs 530
"""
import time
from sol_price_fetcher import get_sol_price_usd

class PriceCache:
    def __init__(self):
        self.prices = {}  # {mint: {'mc_usd': x, 'mc_sol': x, 'last_update': timestamp}}
        self.sol_price = get_sol_price_usd()
        self.sol_price_last_update = time.time()

    def update_from_trade(self, mint, mc_sol):
        """Met a jour le prix depuis un trade WebSocket"""
        # Rafraichir le prix SOL toutes les 30s
        if time.time() - self.sol_price_last_update > 30:
            self.sol_price = get_sol_price_usd()
            self.sol_price_last_update = time.time()

        mc_usd = mc_sol * self.sol_price

        self.prices[mint] = {
            'mc_sol': mc_sol,
            'mc_usd': mc_usd,
            'sol_price_usd': self.sol_price,
            'last_update': time.time(),
            'success': True
        }

    def update_from_create(self, mint, mc_sol):
        """Met a jour le prix depuis un evenement de creation"""
        self.update_from_trade(mint, mc_sol)

    def get_price(self, mint):
        """Recupere le prix depuis le cache"""
        if mint in self.prices:
            data = self.prices[mint]
            # Verifier que le prix n'est pas trop vieux (max 60s)
            if time.time() - data['last_update'] < 60:
                return data

        # Pas de prix en cache ou trop vieux
        return {
            'mc_sol': 0,
            'mc_usd': 0,
            'sol_price_usd': self.sol_price,
            'last_update': 0,
            'success': False
        }

    def has_recent_price(self, mint, max_age=30):
        """Verifie si on a un prix recent pour ce token"""
        if mint in self.prices:
            return time.time() - self.prices[mint]['last_update'] < max_age
        return False

    def cleanup_old(self, max_age=300):
        """Nettoie les prix de plus de 5 minutes"""
        now = time.time()
        to_remove = [mint for mint, data in self.prices.items()
                     if now - data['last_update'] > max_age]
        for mint in to_remove:
            del self.prices[mint]

# Instance globale
price_cache = PriceCache()

def get_token_price_live(mint_address):
    """
    Fonction de compatibilite - utilise le cache au lieu de l'API HTTP
    """
    return price_cache.get_price(mint_address)
