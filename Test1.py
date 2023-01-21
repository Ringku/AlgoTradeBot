# Coding ALgo Orders

# Connect exchange

import ccxt
# print(ccxt.exchanges)
import time
import schedule
# import key_file as k
#   ↕ OR ↕
import key_file_k2kidd as k

phemex = ccxt.phemex({
    'enabaleRateLimit': True,
    'apiKey': k.key,
    'secret': k.secret
})

# bal = phemex.fetch_balance()
# print(bal)

# symbol = 'DOGEUSD'
symbol = 'DOGE/USDT'
size = 50   # quantity
params = {'timeInForce': 'PostOnly', }

ob = phemex.fetch_order_book(symbol)
# print(ob)
bid = ob['bids'][0][0]  # current market price
# current_price_ask = ob['asks'][0][0]
# exit()

buyed = 0.085655  # perches price

profit = 7  # I want to gain
loss = -6  # will be loss

sell_target = buyed + (buyed/100 * profit)  # Sell target
buy_target = buyed + (buyed/100 * loss)   # buy target


print(bid)
print('sell_target =', sell_target)
print('buy_target = ', buy_target)
# exit()


def bot():
    if bid >= sell_target:

        sell = phemex.create_limit_sell_order(symbol, size, bid, params)
        print(sell)
        print(' sell don ')

    elif bid <= buy_target:

        buy = phemex.create_limit_buy_order(symbol, size, bid, params)
        print(buy)
        print(' Buy don ')
    else:
        print('Current price =', bid, ', No Buy / Sell yet ')


time.sleep(5)
print('5 second')

cancel_all_orders = phemex.cancel_all_orders(symbol)
print(f'cancel_all_orders {cancel_all_orders}')


schedule.every(9).seconds.do(bot)
print('9 second')
while True:
    try:
        schedule.run_pending()
    except:
        print('Somossa ache......')
        time.sleep(30)
        print('30 second')

        # #################################
        #             insite date
        # ---------------------------------
        # {'info': {'code': '0', 'msg': '', 'data': [{'currency': 'USD', 'balanceEv': '125600', 'lockedTradingBalanceEv':
        # '0', 'lockedWithdrawEv': '0', 'lastUpdateTimeNs': '1673752473139798883', 'walletVid': '0'}, {'currency': 'USDT', 'balanceEv': '1886153400', 'lockedTradingBalanceEv': '0', 'lockedWithdrawEv': '0', 'lastUpdateTimeNs': '1674104983794142316', 'walletVid': '0'}, {'currency': 'ETH', 'balanceEv': '0', 'lockedTradingBalanceEv': '0', 'lockedWithdrawEv': '0', 'lastUpdateTimeNs': '1673607619196021656', 'walletVid': '0'}, {'currency': 'DOGE', 'balanceEv':
        # '1398600000', 'lockedTradingBalanceEv': '0', 'lockedWithdrawEv': '0', 'lastUpdateTimeNs': '1674104629233467864', 'walletVid': '0'}]}, 'USD': {'free': 12.56, 'used': 0.0, 'total': 12.56}, 'USDT': {'free': 18.861534, 'used': 0.0, 'total': 18.861534}, 'ETH': {'free': 0.0, 'used': 0.0, 'total': 0.0}, 'DOGE': {'free': 13.986, 'used': 0.0,
        # 'total': 13.986}, 'timestamp': 1674104983794, 'datetime': '2023-01-19T05:09:43.794Z', 'free': {'USD': 12.56, 'USDT': 18.861534, 'ETH': 0.0, 'DOGE': 13.986}, 'used': {'USD': 0.0, 'USDT': 0.0, 'ETH': 0.0, 'DOGE': 0.0}, 'total': {'USD': 12.56, 'USDT': 18.861534, 'ETH': 0.0, 'DOGE': 13.986}}
        # total = phemex.fetch_balance(data['total'])
        # print(total)

        # #################################
