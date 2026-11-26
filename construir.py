# Arma index.html desde plantilla.html + datos.json + logo (datos incluidos para abrirlo sin servidor).
import base64, json, pathlib, sys
aqui = pathlib.Path(__file__).parent
datos = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else aqui / 'datos.json'
salida = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else aqui / 'index.html'
logo = 'data:image/png;base64,' + base64.b64encode((aqui / 'docs/marca/utmach-azul.png').read_bytes()).decode()
d = json.dumps(json.loads(datos.read_text()), ensure_ascii=False).replace('</', '<\\/')
salida.write_text((aqui / 'plantilla.html').read_text().replace('__LOGO__', logo).replace('__DATOS__', d))
print('ok', salida)
