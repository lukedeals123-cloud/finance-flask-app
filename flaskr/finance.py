from flask import Blueprint, render_template, request
import yfinance as yf

bp = Blueprint('finance', __name__, url_prefix='/finance')

@bp.route('/', methods=['GET', 'POST'])
def finance_home():
    stock_data = None



    if request.method == 'POST':
        ticker = request.form['ticker']
        info = yf.Ticker(ticker).info

        stock_data = {
            'ticker': ticker.upper(),
            'price': info.get('currentPrice', ''),
            'name': info.get('longName', 'Unknown Company'),
            'market_cap': info.get('marketCap', ''),
            'previous_close': info.get('previousClose', ''),
            'sector': info.get('sector', ''),
            'industry': info.get('industry', ''),
            'country': info.get('country', ''),
            'website': info.get('website', ''),
            'recommendation': info.get('recommendationKey', ''),
            'profit': info.get('profitMargins', ''),
            'earnings': info.get('earningsGrowth', ''),
            'dividends': info.get('dividendYield', ''),


            }

    return render_template('finance.html', stock=stock_data)
