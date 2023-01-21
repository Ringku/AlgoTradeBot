# ######### BOT 2

import pandas as pd
# import key_file as k
#   ↕ OR ↕
import key_file_k2kidd as k
import ccxt
import json
from datetime import date, datetime, timezone, tzinfo
import time
import schedule
import numpy as np
import nice_funcs as n


# Connect exchange
phemex = ccxt.phemex({
    'enabaleRateLimit': True,
    'apiKey': k.key,
    'secret': k.secret
})


# symbol = 'uBTCUSD'
# pos_size = 0.0001
symbol = 'DOGE/USDT'
# symbol = 'ETHUSD'
pos_size = 13
target = 7  # % gain i want
max_loss = -6

params = {'timeInForce': 'PostOnly', }


def bot():

    n.pnl_close(symbol, target, max_loss)

    timeframe = '15m'
    limit = 97
    sma = 20
    df = n.df_sma(symbol, timeframe, limit, sma)
    print(df)

    askbid = n.ask_bid(symbol)
    ask = askbid[0]
    bid = askbid[1]

    # postion info
    allposinfo = n.open_positions(symbol)
    in_pos = allposinfo[1]
    curr_size = allposinfo[2]
    curr_size = int(curr_size)

    sma20_15m = df.iloc[-1][f'sma{sma}_{timeframe}']
    last_close = df.iloc[-1]['close']
    print(f'inpos {in_pos}, curr_size {curr_size}, bid {bid}, ask {ask}, sma20_15m {sma20_15m}, last close {last_close}')

    # if bid > close[-1] - take a long and (if bid > sma20_15) aka if sig == BUY
    # if (bid > last_close) and (bid > sma20_15m):
    if (bid > 0.077624) and (bid > 0.077624):   # 0.087624
        print('make a buy to open order...')
        phemex.cancel_all_orders(symbol)
        askbid = n.ask_bid(symbol)
        ask = askbid[0]
        bid = askbid[1]
        orderprice = bid * .999
        print(f'ask >>>> {ask}, bid > {bid}, orderprice {orderprice},')
        phemex.create_limit_buy_order(symbol, pos_size, orderprice, params)
        print('just made a buy order because there was engulfing candle... sleep 2mins')
        time.sleep(120)

    elif (bid < last_close) and (bid < sma20_15m):
        print('make a sell to open order...')
        phemex.cancel_all_orders(symbol)
        askbid = n.ask_bid(symbol)
        ask = askbid[0]
        bid = askbid[1]
        orderprice = ask * 1.001
        phemex.create_limit_sell_order(symbol, pos_size, orderprice, params)
        print('just made a sell order because there was engulfing candle... sleep 2mins')
        time.sleep(120)
    else:
        print('not making an order...')


# set to run all day
schedule.every(28).seconds.do(bot)

while True:
    try:
        schedule.run_pending()
    except:
        print('++++++ MAYBE AN INTERNET PROBLEM.. SLeeping 30s')
        time.sleep(30)
