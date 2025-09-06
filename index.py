import shodan
from collections import defaultdict

API_KEY = "IxUgSmanli5Ui1lp700D7j8OcEeokPpO"   
QUERY = 'city:"Guatemala" country:GT' 

CARNET = "1990-21-3769"
NOMBRE = "Franklin Alexander Simalij Yancoba"
CURSO = "Seguridad y Auditoria de sistemas"
SECCION = "B"

api = shodan.Shodan(API_KEY)

try:
    resultados = api.search(QUERY)
    print("="*70)
    print("RESULTADOS DE SHODAN")
    print(f"Query: {QUERY}")
    print("="*70)

    unique_ips = set()
    ports_to_ips = defaultdict(set)

    for servicio in resultados['matches']:
        ip = servicio.get("ip_str")
        port = servicio.get("port")
        city = servicio.get("location", {}).get("city")
        country = servicio.get("location", {}).get("country_name")

        print(f"- IP: {ip} | Puerto: {port} | Ciudad: {city} | País: {country}")

        if ip:
            unique_ips.add(ip)
            if port:
                ports_to_ips[port].add(ip)

    print("\n" + "="*70)
    print("RESUMEN")
    print("="*70)
    print(f"Total de direcciones IP identificadas (únicas): {len(unique_ips)}")
    print("Total de IPs por puerto abierto:")
    for port, ips in ports_to_ips.items():
        print(f"  - Puerto {port}: {len(ips)} IP(s)")

    print("\n" + "="*70)
    print("DATOS DEL ESTUDIANTE")
    print("="*70)
    print(f"Carnet  : {CARNET}")
    print(f"Nombre  : {NOMBRE}")
    print(f"Curso   : {CURSO}")
    print(f"Sección : {SECCION}")

except shodan.APIError as e:
    print("Error en la API:", e)
    print("DATOS DEL ESTUDIANTE")
    print("="*70)
    print(f"Carnet  : {CARNET}")
    print(f"Nombre  : {NOMBRE}")
    print(f"Curso   : {CURSO}")
    print(f"Sección : {SECCION}")
