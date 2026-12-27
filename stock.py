import json, os, urllib.request

# Agrega o quita enlaces aquí
PRODUCTOS = [
    "https://www.harmony-plants.com/products/alocasia-silver-dragon-variegata",
    "https://www.harmony-plants.com/products/alocasia-frydek-variegata",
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
