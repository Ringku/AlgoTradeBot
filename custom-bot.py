# Coding ALgo Orders

# Connect exchange

import ccxt
# print(ccxt.exchanges)
import time
import schedule
import key_file as k
#   ↕ OR ↕
# import key_file_k2kidd as k

phemex = ccxt.phemex({
    'enabaleRateLimit': True,
    'apiKey': k.key,
    'secret': k.secret
})

bal = phemex.fetch_balance()
print(bal)

symbol = 'DOGE/USDT'
size = 14
# bid = 0.089700  # Sell price
bid = 0.080627  # Buy price
params = {'timeInForce': 'PostOnly', }

# Making an order
# order = phemex.create_limit_buy_order(symbol, size, bid, params)
# sell = phemex.create_limit_sell_order(symbol, size, bid, params)
# print(order)
# print(sell)


def bot():

    buy = phemex.create_limit_buy_order(symbol, size, bid, params)
    print(buy)

    # sell = phemex.create_limit_sell_order(symbol, size, bid, params)
    # print(sell)

    time.sleep(60)
    print('60 second')

    cancel_all_orders = phemex.cancel_all_orders(symbol)
    print(cancel_all_orders)


schedule.every(70).seconds.do(bot)
print('70 second')
while True:
    try:
        schedule.run_pending()
    except:
        print('Somossa ache......')
        time.sleep(30)
        print('30 second')
