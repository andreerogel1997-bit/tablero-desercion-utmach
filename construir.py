# Arma index.html desde plantilla.html + datos.json + logo (datos incluidos para abrirlo sin servidor).
import base64, json, pathlib, sys
aqui = pathlib.Path(__file__).parent
datos = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else aqui / 'datos.json'
salida = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else aqui / 'index.html'
logo = 'data:image/png;base64,' + base64.b64encode((aqui / 'docs/marca/utmach-azul.png').read_bytes()).decode()
d = json.dumps(json.loads(datos.read_text()), ensure_ascii=False).replace('</', '<\\/')
cuerpo = (aqui / 'plantilla.html').read_text().replace('__LOGO__', logo).replace('__DATOS__', d)
salida.write_text('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<meta name="description" content="Prototipo de tablero institucional de deserción estudiantil de grado de la UTMACH (DTDA).">\n' + cuerpo.replace('<div class="franja">', '</head>\n<body>\n<a', 0).replace('<a class="saltar"', '</head>\n<body>\n<a class="saltar"', 1) + '\n</body>\n</html>\n')
print('ok', salida)
