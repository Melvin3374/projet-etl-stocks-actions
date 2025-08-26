import yfinance as yf # <-- Nouvel import !
from datetime import datetime
import psycopg2
from psycopg2 import sql


# Infos de connexion à la base de données PostgreSQL
DB_HOST = "localhost"
DB_PORT = "5434"
DB_NAME = "stonks_db"
DB_USER = "user"
DB_PASS = "password"

# --- 2. FONCTIONS DE TRANSFORMATION ---
def clean_percentage(value_str):
    """Convertit une chaîne comme "-5.2%" en un nombre flottant -5.2"""
    if isinstance(value_str, str):
        return float(value_str.replace('%', ''))
    return float(value_str)

def clean_price(value_str):
    """Convertit une chaîne de prix en nombre flottant."""
    if isinstance(value_str, str):
        # Enlève les symboles non numériques (sauf le point décimal)
        return float(''.join(c for c in value_str if c.isdigit() or c == '.'))
    return float(value_str)


# --- 3. COLLECTE DES DONNÉES VIA API ---
def fetch_stock_data(symbol):
    """Récupère les données pour un symbole boursier via la bibliothèque yfinance."""
    print(f"Récupération des données via yfinance pour {symbol}...")
    try:
        # 1. Créer un objet "Ticker" pour l'action souhaitée
        ticker = yf.Ticker(symbol)

        # 2. Récupérer les informations. 
        info = ticker.info

        current_price = info.get('regularMarketPrice')
        change_percent_ratio = info.get('regularMarketChangePercent')

        # Sécurité : vérifier que les données existent
        if current_price is None or change_percent_ratio is None:
            print(f"Données manquantes pour {symbol}. Peut-être un ticker invalide.")
            return None

        # 4. Transformer les données
        transformed_data = {
            'symbol': symbol,
            'price': float(current_price),
            # On multiplie par 100 pour avoir un vrai pourcentage (0.02 -> 2.0)
            'change_percentage': round(float(change_percent_ratio) * 100, 2),
            'timestamp': datetime.now()
        }

        print(f"Données reçues pour {symbol}: Prix={transformed_data['price']}, Change={transformed_data['change_percentage']}%")
        return transformed_data

    except Exception as e:
        # yfinance peut parfois avoir des ratés, on prévoit une gestion d'erreur
        print(f"Erreur lors de la récupération des données yfinance pour {symbol}: {e}")
        return None

# --- 4. STOCKAGE DES DONNÉES ---
def store_data(data):
    """Insère les données transformées dans la base PostgreSQL."""
    conn = None
    try:
        # Connexion à la base de données
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        cur = conn.cursor()

        # Création de la table si elle n'existe pas
        # La clé primaire sur (symbol, timestamp) évite les doublons exacts au même moment
        cur.execute("""
            CREATE TABLE IF NOT EXISTS stock_data (
                id SERIAL PRIMARY KEY,
                symbol VARCHAR(10) NOT NULL,
                price NUMERIC(10, 2) NOT NULL,
                change_percentage NUMERIC(5, 2) NOT NULL,
                collected_at TIMESTAMP WITH TIME ZONE NOT NULL,
                UNIQUE (symbol, collected_at)
            );
        """)

        # Insertion des données
        insert_query = sql.SQL("""
            INSERT INTO stock_data (symbol, price, change_percentage, collected_at) 
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (symbol, collected_at) DO NOTHING;
        """) # ON CONFLICT gère les doublons

        cur.execute(insert_query, (
            data['symbol'],
            data['price'],
            data['change_percentage'],
            data['timestamp']
        ))

        conn.commit()
        cur.close()
        print(f"Données insérées avec succès pour {data['symbol']}")

    except psycopg2.Error as e:
        print(f"Erreur de base de données : {e}")

    finally:
        if conn is not None:
            conn.close()

# --- SCRIPT PRINCIPAL ---
if __name__ == "__main__":
    symbols_to_track = ["TSLA", "AAPL", "MSFT"] # Actions à suivre

    for symbol in symbols_to_track:
        stock_data = fetch_stock_data(symbol)

        # On ne tente l'insertion que si on a bien reçu les données
        if stock_data:

            print("Données transformées prêtes pour la BDD :")
            print(stock_data)
       
            store_data(stock_data)
