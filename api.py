import requests
import json
fro tabulate import tabulate
def define_api_interface():
    """ 
    demonstrate defining an api interface.
    shows endpoint urls, supported methods, and data format.
    """
    print("/n---defining API interface---")
    api_url="https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=40bebbb93e91b1534984ccc673eea0f2"
    supported_methods=["GET"]
    print(f"API endpoint: {api_url}")
    print(f"supported methods: {supported_methods}")
def remote_api_example():
    print("/n---remote api examples---")
    url_age="https://api.agify.io?name=michael"
    try:
        response=requests.get(url_age)
        response.raise_for_status()
        data=response.json()
        print("Agify API response(predict age):")
        print(tabulate(data.items(), headers=["field", "value"]))
    except requests.exceptions.RequestException as e:
        print("error fetching Agify API:", e)
    url_crypto="https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-Pp93cKiKG67bpNKJVMUpkGhg"
    try:
        response=requests.get(url_crypto)
        response.raise_for_status()
        crypto_data=response.json()
        print("/n coingecko API response (bitcoin price USD):")
        print(tabulate(crypto_data['bitcoin'].items(),headers=["currency","price"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching Coingecko API:",e)
    url_covid="https://disease.sh/v3/covid-19/all"
    try:
        response=requests.get(url_covid)
        response.raise_for_status()
        covid_data=response.json()
        print("\nCOVID-19 Global Cases: {covid_data['cases']:,},Deaths:{covid_data['deaths']:,}")
    except requests.exceptions.RequestException as e:
        print("Error fetching COVID-19 API:",e)