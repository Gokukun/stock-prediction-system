import gradio as gr
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX


stocks_dict = {
    "NVIDIA Corporation": "NVDA",
    "Tesla, Inc.": "TSLA",
    "Plug Power Inc.": "PLUG",
    "Ondas Holdings Inc.": "ONDS",
    "NIO Inc.": "NIO",
    "Opendoor Technologies Inc.": "OPEN",
    "BigBear.ai Holdings, Inc.": "BBAI",
    "American Airlines Group Inc.": "AAL",
    "D-Wave Quantum Inc.": "QBTS",
    "Ambev S.A.": "ABEV",
    "Bitmine Immersion Technologies, Inc.": "BMNR",
    "MARA Holdings, Inc.": "MARA",
    "Coupang, Inc.": "CPNG",
    "Rigetti Computing, Inc.": "RGTI",
    "Intel Corporation": "INTC",
    "Sprott Physical Silver Trust": "PSLV",
    "SoFi Technologies, Inc.": "SOFI",
    "Palantir Technologies Inc.": "PLTR",
    "Rocket Lab Corporation": "RKLB",
    "NuScale Power Corporation": "SMR",
    "Netflix, Inc.": "NFLX",
    "First Majestic Silver Corp.": "AG",
    "Ford Motor Company": "F",
    "NIKE, Inc.": "NKE",
    "B2Gold Corp.": "BTG",
    "AST SpaceMobile, Inc.": "ASTS",
    "Hecla Mining Company": "HL",
    "Grab Holdings Limited": "GRAB",
    "IREN Limited": "IREN",
    "Pfizer Inc.": "PFE",
    "Transocean Ltd.": "RIG",
    "Warner Bros. Discovery, Inc.": "WBD",
    "Apple Inc.": "AAPL",
    "IonQ, Inc.": "IONQ",
    "Coeur Mining, Inc.": "CDE",
    "SoundHound AI, Inc.": "SOUN",
    "Micron Technology, Inc.": "MU",
    "CleanSpark, Inc.": "CLSK",
    "Archer Aviation Inc.": "ACHR",
    "UiPath Inc.": "PATH",
    "Rivian Automotive, Inc.": "RIVN",
    "Cipher Mining Inc.": "CIFR",
    "Freeport-McMoRan Inc.": "FCX",
    "Kenvue Inc.": "KVUE",
    "Recursion Pharmaceuticals, Inc.": "RXRX",
    "Vale S.A.": "VALE",
    "Advanced Micro Devices, Inc.": "AMD",
    "Denison Mines Corp.": "DNN",
    "AT&T Inc.": "T",
    "Endeavour Silver Corp.": "EXK",
    "CoreWeave, Inc.": "CRWV",
    "Bank of America Corporation": "BAC",
    "XPeng Inc.": "XPEV",
    "Novo Nordisk A/S": "NVO",
    "Quantum Computing Inc.": "QUBT",
    "Amazon.com, Inc.": "AMZN",
    "TeraWulf Inc.": "WULF",
    "Broadcom Inc.": "AVGO",
    "Super Micro Computer, Inc.": "SMCI",
    "Robinhood Markets, Inc.": "HOOD",
    "Strategy Inc.": "MSTR",
    "TMC the metals company Inc.": "TMC",
    "Nokia Oyj": "NOK",
    "Snap Inc.": "SNAP",
    "Petrobras": "PBR",
    "Nu Holdings Ltd.": "NU",
    "Venture Global, Inc.": "VG",
    "Comcast Corporation": "CMCSA",
    "Verizon Communications Inc.": "VZ",
    "Oracle Corporation": "ORCL",
    "Energy Transfer LP": "ET",
    "Webull Corporation": "BULL",
    "Joby Aviation, Inc.": "JOBY",
    "AGNC Investment Corp.": "AGNC",
    "Blue Owl Capital Inc.": "OWL",
    "Target Corporation": "TGT",
    "New Gold Inc.": "NGD",
    "Zeta Global Holdings Corp.": "ZETA",
    "Citigroup Inc.": "C",
    "Alphabet Inc.": "GOOGL",
    "Trump Media & Technology Group Corp.": "DJT",
    "The Kraft Heinz Company": "KHC",
    "Hewlett Packard Enterprise Company": "HPE",
    "Carnival Corporation & plc": "CCL",
    "Hims & Hers Health, Inc.": "HIMS",
    "Eos Energy Enterprises, Inc.": "EOSE",
    "Microsoft Corporation": "MSFT",
    "Amcor plc": "AMCR",
    "Cleveland-Cliffs Inc.": "CLF",
    "QuantumScape Corporation": "QS",
    "UWM Holdings Corporation": "UWMC",
    "Walmart Inc.": "WMT",
    "PG&E Corporation": "PCG",
    "Chipotle Mexican Grill, Inc.": "CMG",
    "Riot Platforms, Inc.": "RIOT",
    "Planet Labs PBC": "PL",
    "ImmunityBio, Inc.": "IBRX",
    "Norwegian Cruise Line Holdings Ltd.": "NCLH",
    "Exxon Mobil Corporation": "XOM",
    "PayPal Holdings, Inc.": "PYPL",
    "Permian Resources Corporation": "PR",
    "Sibanye Stillwater Limited": "SBSW",
    "Clearwater Analytics Holdings, Inc.": "CWAN",
    "KeyCorp": "KEY",
    "Altria Group, Inc.": "MO",
    "Huntington Bancshares Incorporated": "HBAN",
    "PDD Holdings Inc.": "PDD",
    "Gerdau S.A.": "GGB",
    "Aurora Innovation, Inc.": "AUR",
    "Pan American Silver Corp.": "PAAS",
    "Vizsla Silver Corp.": "VZLA",
    "Oklo Inc.": "OKLO",
    "Dow Inc.": "DOW",
    "Moderna, Inc.": "MRNA",
    "Itaú Unibanco Holding S.A.": "ITUB",
    "Meta Platforms, Inc.": "META",
    "Pony AI Inc.": "PONY",
    "Cisco Systems, Inc.": "CSCO",
    "Circle Internet Group": "CRCL",
    "Uber Technologies, Inc.": "UBER",
    "Coinbase Global, Inc.": "COIN",
    "Petrobras (Preferred)": "PBR-A",
    "Infosys Limited": "INFY",
    "Alphabet Inc.": "GOOG",
    "Nebius Group N.V.": "NBIS",
    "The Trade Desk, Inc.": "TTD",
    "Occidental Petroleum Corporation": "OXY",
    "Alibaba Group Holding Limited": "BABA",
    "Fermi Inc.": "FRMI",
    "Lucid Group, Inc.": "LCID",
    "DraftKings Inc.": "DKNG",
    "Conagra Brands, Inc.": "CAG",
    "Lam Research Corporation": "LRCX",
    "Bristol-Myers Squibb Company": "BMY",
    "Canadian Imperial Bank of Commerce": "CM",
    "Rocket Companies, Inc.": "RKT",
    "Baytex Energy Corp.": "BTE",
    "Sandisk Corporation": "SNDK",
    "Chagee Holdings Limited": "CHA",
    "Equinox Gold Corp": "EQX"
}


company_names = list(stocks_dict.keys())


def predict_stock(company, model_type, start_date, end_date):
    try:
        symbol = stocks_dict[company]

 
        if not start_date or not end_date:
            return "❌ Please enter both start and end dates.", None, None

        start_date = pd.to_datetime(start_date)
        end_date = pd.to_datetime(end_date)

        if start_date >= end_date:
            return "❌ From Date must be earlier than To Date.", None, None

       
        data = yf.download(symbol, start=start_date, end=end_date, progress=False)

        if data.empty:
            return "❌ No stock data found for the selected date range.", None, None

        close_prices = data["Close"].dropna()

        if len(close_prices) < 30:
            return "❌ Not enough data for forecasting. Select a larger date range.", None, None

      
        if model_type == "ARIMA":
            model = ARIMA(close_prices, order=(1, 1, 1))
        else:
            model = SARIMAX(
                close_prices,
                order=(1, 1, 1),
                seasonal_order=(1, 1, 1, 12),
                enforce_stationarity=False,
                enforce_invertibility=False
            )

        model_fit = model.fit()

        
        steps = 10
        forecast_values = model_fit.forecast(steps=steps)

        last_date = close_prices.index[-1]
        forecast_dates = pd.date_range(
            start=last_date + pd.Timedelta(days=1),
            periods=steps,
            freq="B"
        )

        forecast_df = pd.DataFrame({
            "Date": forecast_dates,
            "Predicted Close Price": forecast_values.values
        })

       
        fig, ax = plt.subplots(figsize=(10, 5))
        close_prices.plot(ax=ax, label="Historical Prices")
        ax.plot(
            forecast_dates,
            forecast_values,
            label="Forecast",
            linestyle="--",
            marker="o"
        )

        ax.set_title(f"{company} Stock Forecast ({model_type})")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price")
        ax.legend()
        ax.grid(True)

        return (
            f"✅ Forecast completed successfully for **{company}**",
            forecast_df,
            fig
        )

    except Exception as e:
        return f"❌ Error occurred: {str(e)}", None, None



with gr.Blocks(theme="soft", title="📈 Stock Prediction System") as demo:

    gr.Markdown("## 📊 Stock Prediction System (ARIMA / SARIMA)")
    gr.Markdown("Predict future stock prices with forecast dates")

    with gr.Row():
        company_dropdown = gr.Dropdown(
            choices=company_names,
            label="🏢 Select Company"
        )

        model_dropdown = gr.Radio(
            choices=["ARIMA", "SARIMA"],
            label=" Select Model",
            value="ARIMA"
        )

    with gr.Row():
        from_date = gr.Textbox(
    label="📅 From Date (YYYY-MM-DD)",
    placeholder="2022-01-01"
)

    to_date = gr.Textbox(
    label="📅 To Date (YYYY-MM-DD)",
    placeholder="2024-01-01"
)


    predict_btn = gr.Button(" Predict")

    status_output = gr.Markdown()
    forecast_table = gr.Dataframe(
        headers=["Date", "Predicted Close Price"],
        label="📅 Forecasted Prices"
    )
    plot_output = gr.Plot()

    predict_btn.click(
        predict_stock,
        inputs=[company_dropdown, model_dropdown, from_date, to_date],
        outputs=[status_output, forecast_table, plot_output]
    )

demo.launch()
