import json
import sqlite3
import database as db
import pyodbc

def lecturaDatos():# ── Cargar el JSON
    iddiario = 102526

    with open("ingresopaises.json", "r", encoding="utf-8") as f:
        datos = json.load(f)

    # ── Conectar a la base de datos
    conn = sqlite3.connect("Paises")
    cur = conn.cursor()

    # ── Recorro cada país y sitio, lo ideal es que más adelante le coloque todos los paises de Europa que falten.
    for pais, sitios in datos.items():


        cur.execute(
            "SELECT idpais, nomenclatura FROM paises WHERE nombrepais = ?",
            (pais,)
        )
        resultado = cur.fetchone()

        if resultado:
            idpais = resultado[0]
            nomenclatura = resultado[1]
        else:
            idpais = None
            nomenclatura = None
            print(f"País no encontrado en la BD: '{pais}'")

        for sitio in sitios:
            iddiario = iddiario + 1
            pais_nombre = pais
            id_site = sitio["id_site"]
            sitename = sitio["sitename"]
            url = sitio["url"]

            print(f"País        : {pais_nombre}")
            print(f"idpais      : {idpais}")
            print(f"nomenclatura: {nomenclatura}")
            print(f"id_site     : {id_site}")
            print(f"sitename    : {sitename}")
            print(f"url         : {url}")
            print(f'iddiario    : {iddiario}')
            print()
            grabardatosOP(pais_nombre, idpais,iddiario,nomenclatura,id_site,sitename,url)

    conn.close()

def grabardatosOP(pais_nombre,idpais,iddiario,nomenclatura,id_site,sitename,url ):

    sqlquery = (
        f"INSERT INTO [dbo].[PortalesWebOP] ("
        f"[id_site], [name], [url], [id_diario], [domain], "
        f"[mvisit], [unique_mobile_visit], [unique_desktop_visit], [unique_visit], [unique_daily_visit], "
        f"[page_per_visit], [rank_global], [rank_country], [url_common], [countrycode], "
        f"[countryname],[id_pais],[descargar], [fecha_ingreso]) "
        f"VALUES ("
        f"{id_site}, '{sitename}', '{url}', {iddiario}, '{url}', "
        f"0, 0, 0, 0, 0, "
        f"0, 0, 0, '{url}', '{nomenclatura}', "
        f"'{pais_nombre}',{idpais}, 0, GETDATE())"
    )
    print (sqlquery)

            #f" values ({idnoticiaLP},{idnoticiaSB}, '{alrededor}', {codigo});")
    cursor = db.database05.cursor()

    try:
        cursor.execute(sqlquery)
        cursor.commit()
        # cursor.close()

    except pyodbc.Error as ex:
         print(ex)
         cursor.close()

if __name__ == '__main__':
    lecturaDatos()