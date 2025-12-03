from flask import Flask, render_template, request
import csv

app = Flask(__name__)
#rangos 
def cargar_rangos():
    rangos = []
    with open("data/ranges_ip.csv", newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            # Sanitizar keys y valores
            min_ips = int(row["min_ips"].strip())
            max_ips = int(row["max_ips"].strip())
            horas_herramienta = int(row["horas_herramienta"].strip())
            horas_manuales = int(row["horas_manuales"].strip())

            rangos.append({
                "min_ips": min_ips,
                "max_ips": max_ips,
                "horas_herramienta": horas_herramienta,
                "horas_manuales": horas_manuales
            })

    return rangos
#rangos mobile
def cargar_rangos_mobile():
    rangos = []
    with open("data/mobile_apps.csv", newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            # Sanitizar keys y valores
            min_apps = int(row["min_apps"].strip())
            max_apps = int(row["max_apps"].strip())
            horas_herramienta = int(row["horas_herramienta"].strip())
            horas_manuales = int(row["horas_manuales"].strip())

            rangos.append({
                "min_apps": min_apps,
                "max_apps": max_apps,
                "horas_herramienta": horas_herramienta,
                "horas_manuales": horas_manuales
            })

    return rangos
#rangos wifi
def cargar_rangos_wifi():
    rangos = []
    with open("data/wifi.csv", newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            # Sanitizar keys y valores
            min_bssid = int(row["min_bssid"].strip())
            max_bssid = int(row["max_bssid"].strip())
            horas_herramienta = int(row["horas_herramienta"].strip())
            horas_manuales = int(row["horas_manuales"].strip())

            rangos.append({
                "min_bssid": min_bssid,
                "max_bssid": max_bssid,
                "horas_herramienta": horas_herramienta,
                "horas_manuales": horas_manuales
            })

    return rangos

#rangos web
def cargar_rangos_web():
    rangos = []
    with open("data/web_apps.csv", newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            # Sanitizar keys y valores
            min_apps = int(row["min_apps"].strip())
            max_apps = int(row["max_apps"].strip())
            horas_herramienta = int(row["horas_herramienta"].strip())
            horas_manuales = int(row["horas_manuales"].strip())

            rangos.append({
                "min_apps": min_apps,
                "max_apps": max_apps,
                "horas_herramienta": horas_herramienta,
                "horas_manuales": horas_manuales
            })
    return rangos

@app.route("/", methods=["GET", "POST"])
def cotizar():
    if request.method == "GET":
        return render_template("form.html")

    # POST
    ips = int(request.form["ips"])
    costo_hora = float(request.form["costo_hora"])
    margen = float(request.form["margen"])

    rangos = cargar_rangos()

    # Buscar el rango correcto
    resultado = next(
        (r for r in rangos if r["min_ips"] <= ips <= r["max_ips"]),
        None
    )

    if resultado is None:
        return "❌ Fuera de rango definido"

    horas = resultado["horas_herramienta"] + resultado["horas_manuales"]
    costo = horas * costo_hora
    precio_final = costo / (1 - margen)

    return render_template(
        "result.html",
        ips=ips,
        horas=horas,
        costo=costo,
        precio=precio_final
    )

#Start to mobile
@app.route("/mobile", methods=["GET", "POST"])
def mobile():
    if request.method == "GET":
        return render_template("mobile_form.html")

    # POST
    ips = int(request.form["ips"])
    costo_hora = float(request.form["costo_hora"])
    margen = float(request.form["margen"])

    rangos = cargar_rangos_mobile()

    # Buscar el rango correcto
    resultado = next(
        (r for r in rangos if r["min_apps"] <= ips <= r["max_apps"]),
        None
    )

    if resultado is None:
        return "❌ Fuera de rango definido"

    horas = resultado["horas_herramienta"] + resultado["horas_manuales"]
    costo = horas * costo_hora
    precio_final = costo / (1 - margen)

    return render_template(
        "mobile_result.html",
        ips=ips,
        horas=horas,
        costo=costo,
        precio=precio_final
    )  

#Start WiFi
@app.route("/wifi", methods=["GET", "POST"])
def wifi():
    if request.method == "GET":
        return render_template("wifi_form.html")

    # POST
    ips = int(request.form["ips"])
    costo_hora = float(request.form["costo_hora"])
    margen = float(request.form["margen"])

    rangos = cargar_rangos_wifi()

    # Buscar el rango correcto
    resultado = next(
        (r for r in rangos if r["min_bssid"] <= ips <= r["max_bssid"]),
        None
    )

    if resultado is None:
        return "❌ Fuera de rango definido"

    horas = resultado["horas_herramienta"] + resultado["horas_manuales"]
    costo = horas * costo_hora
    precio_final = costo / (1 - margen)

    return render_template(
        "wifi_result.html",
        ips=ips,
        horas=horas,
        costo=costo,
        precio=precio_final
    ) 

#Start to web
@app.route("/web", methods=["GET", "POST"])
def web():
    if request.method == "GET":
        return render_template("web_form.html")

    # POST
    ips = int(request.form["ips"])
    costo_hora = float(request.form["costo_hora"])
    margen = float(request.form["margen"])

    rangos = cargar_rangos_web()

    # Buscar el rango correcto
    resultado = next(
        (r for r in rangos if r["min_apps"] <= ips <= r["max_apps"]),
        None
    )

    if resultado is None:
        return "❌ Fuera de rango definido"

    horas = resultado["horas_herramienta"] + resultado["horas_manuales"]
    costo = horas * costo_hora
    precio_final = costo / (1 - margen)

    return render_template(
        "web_result.html",
        ips=ips,
        horas=horas,
        costo=costo,
        precio=precio_final
    )  

if __name__ == "__main__":
    app.run(debug=True)
