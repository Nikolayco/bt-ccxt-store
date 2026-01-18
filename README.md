# bt-ccxt-store (NikolayCo Version)

This library serves as a robust bridge between **Backtrader** and **CCXT**, allowing you to use hundreds of cryptocurrency exchanges in your Backtrader strategies for both backtesting and live trading. It has been extensively optimized and bug-fixed for production use.

Bu kütüphane, **Backtrader** ve **CCXT** arasında güçlü bir köprü görevi görerek, yüzlerce kripto para borsasını Backtrader stratejilerinizde hem backtest hem de canlı işlem ("live trading") için kullanmanıza olanak tanır. Prodüksiyon kullanımı için kapsamlı bir şekilde optimize edilmiş ve hatalardan arındırılmıştır.

---

## 🇬🇧 English

### Features
- **Backtrader Integration:** Seamlessly use CCXT exchanges as data feeds and brokers in Backtrader.
- **Improved Stability:** Includes fixes for common issues like `None` responses from exchanges (Issue #60) and other bugs found in the original repository.
- **Live Trading & Backtesting:** Support for both fetching historical data and executing live trades.

### Installation

You can install this package directly from GitHub using `pip`:

```bash
pip install git+https://github.com/Nikolayco/bt-ccxt-store.git
```

Alternatively, you can clone the repository and install it manually:

```bash
git clone https://github.com/Nikolayco/bt-ccxt-store.git
cd bt-ccxt-store
pip install -e .
```

*Note: Make sure you have `backtrader` and `ccxt` installed.*

### Usage

Here is a basic example of how to use the store in your Backtrader script:

```python
import backtrader as bt
from ccxtbt import CCXTStore

# 1. Define the config for your exchange
config = {
    'apiKey': 'YOUR_API_KEY',
    'secret': 'YOUR_SECRET_KEY',
    'enableRateLimit': True,
}

# 2. Initialize the Store
store = CCXTStore(exchange='binance', currency='USDT', config=config, retries=5, debug=False)

# 3. Get the Broker and Feed
broker = store.getbroker()
data = store.getdata(dataname='BTC/USDT', timeframe=bt.TimeFrame.Minutes, compression=1)

# 4. Add to Cerebro
cerebro = bt.Cerebro()
cerebro.setbroker(broker)
cerebro.adddata(data)

# 5. Run
cerebro.run()
```

---

## 🇹🇷 Türkçe

### Özellikler
- **Backtrader Entegrasyonu:** CCXT borsalarını Backtrader içinde veri kaynağı ve aracı kurum (broker) olarak sorunsuz bir şekilde kullanın.
- **Artırılmış Kararlılık:** Orijinal depodaki yaygın hatalar (örneğin borsalardan dönen boş yanıtlar) ve diğer sorunlar giderilmiştir.
- **Canlı İşlem ve Backtest:** Hem geçmiş verileri çekme hem de canlı emir iletimi desteği sunar.

### Kurulum

Bu paketi doğrudan GitHub üzerinden `pip` ile kurabilirsiniz:

```bash
pip install git+https://github.com/Nikolayco/bt-ccxt-store.git
```

Alternatif olarak, depoyu klonlayıp manuel kurulum yapabilirsiniz:

```bash
git clone https://github.com/Nikolayco/bt-ccxt-store.git
cd bt-ccxt-store
pip install -e .
```

*Not: Sisteminizde `backtrader` ve `ccxt` kütüphanelerinin kurulu olduğundan emin olun.*

### Kullanım

Backtrader kodunuzda bu kütüphaneyi nasıl kullanacağınıza dair temel bir örnek:

```python
import backtrader as bt
from ccxtbt import CCXTStore

# 1. Borsa ayarlarını tanımlayın
config = {
    'apiKey': 'API_ANAHTARINIZ',
    'secret': 'GİZLİ_ANAHTARINIZ',
    'enableRateLimit': True,
}

# 2. Store (Depo) yapısını başlatın
store = CCXTStore(exchange='binance', currency='USDT', config=config, retries=5, debug=False)

# 3. Broker ve Veri kaynağını alın
broker = store.getbroker()
data = store.getdata(dataname='BTC/USDT', timeframe=bt.TimeFrame.Minutes, compression=1)

# 4. Cerebro'ya ekleyin
cerebro = bt.Cerebro()
cerebro.setbroker(broker)
cerebro.adddata(data)

# 5. Çalıştırın
cerebro.run()
```
