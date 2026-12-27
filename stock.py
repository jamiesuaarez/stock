import json, os, urllib.request

# Agrega o quita enlaces aquí
PRODUCTOS = [
    "https://www.harmony-plants.com/products/alocasia-silver-dragon-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-amazonica-variegata-sektorial",
    "https://www.harmony-plants.com/en/products/alocasia-wentii-albo-pink-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-black-velvet-pink-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-dragon-scale-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-jacklyn",
    "https://www.harmony-plants.com/en/products/alocasia-polly-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-lauterbachiana-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-melo-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-polly-aurea",
    "https://www.harmony-plants.com/en/products/alocasia-ninja-variegata-1",
    "https://www.harmony-plants.com/en/products/alocasia-antoro-velvet",
    "https://www.harmony-plants.com/en/products/alocasia-bambino-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-nobilis-pink-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-purple-veins",
    "https://www.harmony-plants.com/en/products/alocasia-heart-baloon",
    "https://www.harmony-plants.com/en/products/alocasia-dragon-scale-variegata-large",
    "https://www.harmony-plants.com/en/products/alocasia-cuprea-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-loco",
    "https://www.harmony-plants.com/en/products/alocasia-ninja-mint-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-longiloba-purple",
    "https://www.harmony-plants.com/en/products/alocasia-bambino-aurea",
    "https://www.harmony-plants.com/en/products/alocasia-azlanii",
    "https://www.harmony-plants.com/en/products/alocasia-azlanii-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-maharani-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-zebrina-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-sabrina-albo-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-zebrina-mint-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-black-stam-variegata-b-ware",
    "https://www.harmony-plants.com/en/products/alocasia-sinuata-albo-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-dragon-scale-splash-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-scalprum-aurea-variegata",
    "https://www.harmony-plants.com/en/products/alocasia-wentii-variegata-pink-frekkels",
    "https://www.harmony-plants.com/en/products/alocasia-venom-aurea",
    "https://www.harmony-plants.com/en/products/begonia-maculata-pink-variegata-low-variegata",
    "https://www.harmony-plants.com/en/products/begonia-maculata-pink-variegata-high-variegata-with-2-leafes",
    "https://www.harmony-plants.com/en/products/begonia-maculata-pink-variegata-high-variegata",
    "https://www.harmony-plants.com/en/products/begonia-snowcap-pink-variegata",
    "https://www.harmony-plants.com/en/products/begonia-pink-lady"
    
]
ARCHIVO = "estado.json"

def pedir(url, datos=None):
    cabeceras = {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=datos, headers=cabeceras)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def avisar(texto):
    url = f"https://api.telegram.org/bot{os.environ['TELEGRAM_TOKEN']}/sendMessage"
    pedir(url, json.dumps({"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": texto}).encode())

def main():
    try:
        with open(ARCHIVO) as f:
            estado = json.load(f)
    except FileNotFoundError:
        estado = {}

    errores = 0
    for url in PRODUCTOS:
        try:
            producto = pedir(url + ".js")  # datos públicos de Shopify
            nuevo = {str(v["id"]): v["available"] for v in producto["variants"]}
            antes = estado.get(url)
            lineas = []
            for v in producto["variants"]:
                vid = str(v["id"])
                if antes is None or antes.get(vid) != v["available"]:
                    nombre = "" if v["title"] == "Default Title" else v["title"] + ": "
                    lineas.append(nombre + ("✅ DISPONIBLE" if v["available"] else "❌ Agotado"))
            if lineas:
                avisar("\n".join([producto["title"], *lineas, url]))
            estado[url] = nuevo
        except Exception as e:
            errores += 1
            print("Error en", url, e)

    with open(ARCHIVO, "w") as f:
        json.dump(estado, f, indent=2)
    if errores:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
