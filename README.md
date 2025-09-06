## Prueba con Postman

También se probó directamente con la **API REST de Shodan** desde Postman, usando el endpoint:

https://api.shodan.io/api-info?key=IxUgSmanli5Ui1lp700D7j8OcEeokPpO

La respuesta fue:

{
    "scan_credits": 0,
    "usage_limits": {
        "scan_credits": 0,
        "query_credits": 0,
        "monitored_ips": 0
    },
    "plan": "oss",
    "https": false,
    "unlocked": false,
    "query_credits": 0,
    "monitored_ips": 0,
    "unlocked_left": 0,
    "telnet": false
}

esto evidencia que para hacer uso del API de shodan es necesario contar con un plan para poder tener acceso al mismo
