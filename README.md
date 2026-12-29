# Check-in Radar

Aplicación nativa de Windows, escrita en Blood, para ver los pasajeros con check-in próximo: rutas en el mapa, fechas, aerolínea, localizador y estado.

## Conectar el calendario (una sola vez)

1. En Google Calendar abre **Configuración** y elige tu calendario en la columna izquierda.
2. En **Integrar el calendario**, copia la **Dirección secreta en formato iCal**.
3. Abre `CheckinRadar.exe`, pégala y pulsa **Conectar**.

Esa dirección da acceso de lectura a todo el calendario: no la compartas. La app la guarda cifrada con tu usuario de Windows en `%APPDATA%\CheckinRadar`. **Ajustes → Desconectar** borra la dirección y la copia local.

## Cómo funciona

- Lee los eventos cuyo título contiene «Check-in», con el protocolo de la habilidad *agendar-checkin-vuelos*: `✈️ Check-in AEROLÍNEA · APELLIDO/NOMBRE +N · LOCALIZADOR (Ida BGA→BOG)`. `+N` son los acompañantes del titular; no se distinguen adultos y menores.
- Se actualiza cada 5 minutos y al pulsar el botón de recarga. Google puede tardar en reflejar cambios en el iCal.
- Al abrir no hay ninguna ruta ni reserva elegida: el mapa muestra todas las rutas del filtro y el listado ocupa todo el panel.
- Pulsa un pasajero para resaltar su recorrido en el mapa, o pulsa una ruta del mapa para ver en el listado solo a quienes viajan en ella (ida y regreso cuentan como la misma ruta). Para quitar el filtro, pulsa la etiqueta con la ✕ o la misma ruta.
- Pulsa una barra de **Aperturas de check-in** para ver en el listado y en el mapa solo los check-ins que abren ese día, aunque la pestaña o el rango los dejen fuera.
- Un clic fuera (zona vacía, tarjetas o un día sin aperturas) quita la fecha, la ruta y el pasajero elegidos y vuelve a encuadrar el mapa. La pestaña, el rango, la aerolínea y la búsqueda no cambian.
- No escribe en el calendario ni hace check-ins. **Hacer check-in** copia el localizador y abre la web de la aerolínea; **Ver en calendario** abre el evento para marcarlo como hecho.
- Las horas de apertura y salida son de Colombia. La lista de vuelos muestra la hora local de cada aeropuerto.

## Modos de prueba

- `CheckinRadar.exe --demo`: pasajeros inventados.
- `CheckinRadar.exe --ics archivo.ics`: lee un archivo en vez del calendario.

## Compilar

```powershell
powershell -ExecutionPolicy Bypass -File build.ps1 -Test
```

Necesita Blood 0.0.26 y LLVM 23 en `%USERPROFILE%\blood-dev`.

| Paquete | Contenido |
|---|---|
| `model` | Tipos compartidos y fechas |
| `feed` | Lector del iCal |
| `geo` | Aeropuertos, proyección y mapa de puntos |
| `win` | Red, cifrado, portapapeles y apertura de enlaces |
| `app` | Interfaz y bucle principal |

Costas: Natural Earth (dominio público).
