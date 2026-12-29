"""Genera airports.blood a partir de esta tabla (IATA, lat, lon, ciudad, país).

Uso: python -P gen_airports.py ../airports.blood
Se ordena aquí para que `find` pueda usar búsqueda binaria sin preparar nada al arrancar.
"""
import sys

TABLE = """
# Colombia
BOG 4.7016 -74.1469 Bogotá
BGA 7.1265 -73.1848 Bucaramanga
MDE 6.1645 -75.4231 Medellín
EOH 6.2205 -75.5906 Medellín
CTG 10.4424 -75.5130 Cartagena
ADZ 12.5836 -81.7112 San Andrés
PVA 13.3569 -81.3583 Providencia
BAQ 10.8896 -74.7808 Barranquilla
CUC 7.9276 -72.5115 Cúcuta
SMR 11.1196 -74.2306 Santa Marta
CLO 3.5432 -76.3816 Cali
PEI 4.8127 -75.7395 Pereira
AXM 4.4528 -75.7664 Armenia
MZL 5.0296 -75.4647 Manizales
NVA 2.9502 -75.2940 Neiva
IBE 4.4216 -75.1333 Ibagué
VVC 4.1679 -73.6138 Villavicencio
EYP 5.3191 -72.3840 Yopal
MTR 8.8237 -75.8258 Montería
APO 7.8120 -76.7164 Apartadó
LET -4.1935 -69.9432 Leticia
RCH 11.5262 -72.9260 Riohacha
VUP 10.4350 -73.2495 Valledupar
UIB 5.6908 -76.6412 Quibdó
PPN 2.4544 -76.6093 Popayán
PSO 1.3963 -77.2915 Pasto
TCO 1.8144 -78.7492 Tumaco
AUC 7.0689 -70.7369 Arauca
EJA 7.0243 -73.8068 Barrancabermeja
GPI 2.5701 -77.8986 Guapi
FLA 1.5892 -75.5644 Florencia
LQM -0.1823 -74.7708 Puerto Leguízamo
BSC 6.2029 -77.3947 Bahía Solano
PCR 6.1847 -67.4932 Puerto Carreño
MVP 1.2537 -70.2339 Mitú
SVI 2.1522 -74.7663 San Vicente del Caguán
CZU 9.3327 -75.2856 Corozal
PUU 0.5052 -76.5008 Puerto Asís
NQU 5.6964 -77.2806 Nuquí
RVE 6.9181 -71.8619 Saravena
PDA 3.8535 -67.9062 Inírida
SJE 2.5797 -72.6394 San José del Guaviare
TME 6.4511 -71.7603 Tame
LMC 2.1730 -73.7862 La Macarena
VGZ 0.9788 -76.6056 Villagarzón
TLU 9.5095 -75.5854 Tolú
BUN 3.8196 -76.9898 Buenaventura
PTX 1.8578 -76.0857 Pitalito
IPI 0.8619 -77.6718 Ipiales
OCV 8.3151 -73.3583 Ocaña
# Panamá
PTY 9.0714 -79.3835 Ciudad de Panamá
PAC 8.9733 -79.5556 Ciudad de Panamá
# México
CUN 21.0365 -86.8771 Cancún
MEX 19.4363 -99.0721 Ciudad de México
GDL 20.5218 -103.3112 Guadalajara
MTY 25.7785 -100.1069 Monterrey
SJD 23.1518 -109.7211 Los Cabos
PVR 20.6801 -105.2544 Puerto Vallarta
TLC 19.3371 -99.5660 Toluca
NLU 19.7561 -99.0153 Ciudad de México
MID 20.9370 -89.6577 Mérida
TQO 20.1697 -87.6603 Tulum
# República Dominicana
PUJ 18.5674 -68.3634 Punta Cana
SDQ 18.4297 -69.6689 Santo Domingo
STI 19.4061 -70.6047 Santiago de los Caballeros
# Puerto Rico
SJU 18.4394 -66.0018 San Juan
# Aruba
AUA 12.5014 -70.0152 Aruba
# Curazao
CUR 12.1889 -68.9598 Curazao
# Cuba
HAV 22.9892 -82.4091 La Habana
VRA 23.0344 -81.4353 Varadero
# Jamaica
MBJ 18.5037 -77.9134 Montego Bay
KIN 17.9357 -76.7875 Kingston
# Costa Rica
SJO 9.9939 -84.2088 San José
LIR 10.5933 -85.5444 Liberia
# Guatemala
GUA 14.5833 -90.5275 Ciudad de Guatemala
# El Salvador
SAL 13.4409 -89.0557 San Salvador
# Honduras
TGU 14.0609 -87.2172 Tegucigalpa
SAP 15.4526 -87.9236 San Pedro Sula
XPL 14.3824 -87.6212 Comayagua
# Nicaragua
MGA 12.1415 -86.1682 Managua
# Belice
BZE 17.5391 -88.3082 Ciudad de Belice
# Bahamas
NAS 25.0390 -77.4662 Nasáu
# San Martín
SXM 18.0410 -63.1089 San Martín
# Barbados
BGI 13.0746 -59.4925 Bridgetown
# Trinidad y Tobago
POS 10.5954 -61.3372 Puerto España
# Perú
LIM -12.0219 -77.1143 Lima
CUZ -13.5357 -71.9388 Cusco
AQP -16.3411 -71.5831 Arequipa
# Ecuador
UIO -0.1292 -78.3575 Quito
GYE -2.1574 -79.8836 Guayaquil
GPS -0.4538 -90.2659 Islas Galápagos
# Venezuela
CCS 10.6031 -66.9906 Caracas
VLN 10.1497 -67.9284 Valencia
MAR 10.5582 -71.7279 Maracaibo
PMV 10.9126 -63.9666 Porlamar
# Argentina
EZE -34.8222 -58.5358 Buenos Aires
AEP -34.5592 -58.4156 Buenos Aires
COR -31.3236 -64.2080 Córdoba
MDZ -32.8317 -68.7929 Mendoza
BRC -41.1512 -71.1575 Bariloche
IGR -25.7373 -54.4734 Puerto Iguazú
USH -54.8433 -68.2958 Ushuaia
# Brasil
GIG -22.8100 -43.2506 Río de Janeiro
SDU -22.9105 -43.1631 Río de Janeiro
GRU -23.4356 -46.4731 São Paulo
CGH -23.6261 -46.6564 São Paulo
BSB -15.8711 -47.9186 Brasilia
SSA -12.9086 -38.3225 Salvador de Bahía
REC -8.1265 -34.9236 Recife
FLN -27.6703 -48.5525 Florianópolis
FOR -3.7763 -38.5326 Fortaleza
MAO -3.0386 -60.0497 Manaos
IGU -25.6003 -54.4850 Foz de Iguazú
# Chile
SCL -33.3930 -70.7858 Santiago de Chile
PUQ -53.0026 -70.8546 Punta Arenas
# Paraguay
ASU -25.2400 -57.5200 Asunción
# Uruguay
MVD -34.8384 -56.0308 Montevideo
# Bolivia
LPB -16.5133 -68.1923 La Paz
VVI -17.6448 -63.1354 Santa Cruz de la Sierra
# Estados Unidos
MIA 25.7959 -80.2870 Miami
FLL 26.0726 -80.1527 Fort Lauderdale
MCO 28.4294 -81.3090 Orlando
TPA 27.9755 -82.5332 Tampa
JFK 40.6398 -73.7789 Nueva York
LGA 40.7772 -73.8726 Nueva York
EWR 40.6925 -74.1687 Newark
BOS 42.3643 -71.0052 Boston
IAD 38.9445 -77.4558 Washington
DCA 38.8521 -77.0377 Washington
ATL 33.6367 -84.4281 Atlanta
ORD 41.9786 -87.9048 Chicago
DFW 32.8968 -97.0380 Dallas
IAH 29.9844 -95.3414 Houston
LAX 33.9425 -118.4081 Los Ángeles
SFO 37.6190 -122.3749 San Francisco
LAS 36.0801 -115.1522 Las Vegas
SEA 47.4490 -122.3093 Seattle
DEN 39.8617 -104.6732 Denver
CLT 35.2140 -80.9431 Charlotte
PHL 39.8719 -75.2411 Filadelfia
# Canadá
YYZ 43.6772 -79.6306 Toronto
YUL 45.4706 -73.7408 Montreal
YVR 49.1939 -123.1844 Vancouver
# España
MAD 40.4719 -3.5626 Madrid
BCN 41.2971 2.0785 Barcelona
SVQ 37.4180 -5.8931 Sevilla
VLC 39.4893 -0.4816 Valencia
AGP 36.6749 -4.4991 Málaga
BIO 43.3011 -2.9106 Bilbao
PMI 39.5517 2.7388 Palma de Mallorca
ALC 38.2822 -0.5582 Alicante
SCQ 42.8963 -8.4151 Santiago de Compostela
TFN 28.4827 -16.3415 Tenerife
LPA 27.9319 -15.3866 Gran Canaria
# Portugal
LIS 38.7813 -9.1359 Lisboa
OPO 41.2481 -8.6814 Oporto
# Reino Unido
LHR 51.4706 -0.4619 Londres
LGW 51.1481 -0.1903 Londres
# Francia
CDG 49.0128 2.5500 París
ORY 48.7253 2.3594 París
# Países Bajos
AMS 52.3086 4.7639 Ámsterdam
# Bélgica
BRU 50.9014 4.4844 Bruselas
# Alemania
FRA 50.0333 8.5706 Fráncfort
MUC 48.3538 11.7861 Múnich
BER 52.3667 13.5033 Berlín
# Suiza
ZRH 47.4647 8.5492 Zúrich
GVA 46.2381 6.1090 Ginebra
# Italia
FCO 41.8003 12.2389 Roma
MXP 45.6306 8.7281 Milán
LIN 45.4451 9.2767 Milán
VCE 45.5053 12.3519 Venecia
FLR 43.8100 11.2051 Florencia
NAP 40.8860 14.2908 Nápoles
# Grecia
ATH 37.9364 23.9445 Atenas
# Austria
VIE 48.1103 16.5697 Viena
# Chequia
PRG 50.1008 14.2600 Praga
# Hungría
BUD 47.4369 19.2556 Budapest
# Dinamarca
CPH 55.6179 12.6560 Copenhague
# Suecia
ARN 59.6519 17.9186 Estocolmo
# Noruega
OSL 60.1939 11.1004 Oslo
# Finlandia
HEL 60.3172 24.9633 Helsinki
# Irlanda
DUB 53.4213 -6.2701 Dublín
# Turquía
IST 41.2753 28.7519 Estambul
# Emiratos Árabes Unidos
DXB 25.2528 55.3644 Dubái
# Catar
DOH 25.2731 51.6081 Doha
# Israel
TLV 32.0114 34.8867 Tel Aviv
# Egipto
CAI 30.1219 31.4056 El Cairo
# Marruecos
CMN 33.3675 -7.5900 Casablanca
# Japón
HND 35.5523 139.7797 Tokio
NRT 35.7647 140.3864 Tokio
# Corea del Sur
ICN 37.4691 126.4505 Seúl
# Singapur
SIN 1.3502 103.9944 Singapur
# Tailandia
BKK 13.6811 100.7473 Bangkok
# Australia
SYD -33.9461 151.1772 Sídney
"""


def main():
    rows, country = [], ""
    for line in TABLE.strip().splitlines():
        if line.startswith("# "):
            country = line[2:]
            continue
        iata, lat, lon, city = line.split(" ", 3)
        assert len(iata) == 3 and iata.isupper() and abs(float(lat)) < 85 and abs(float(lon)) < 180
        rows.append((iata, float(lat), float(lon), city, country))
    rows.sort()
    assert len({r[0] for r in rows}) == len(rows)
    with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as o:
        o.write("// Generado por tools/gen_airports.py. No editar: cambia la tabla del generador.\n")
        o.write("namespace geo\n\n")
        o.write("priv const AIRPORTS: u64 = %d\n\n" % len(rows))
        o.write("/// Códigos IATA ordenados y pegados, tres bytes cada uno.\n")
        o.write('priv const CODES: [u8; %d] = b"%s"\n\n' % (3 * len(rows), "".join(r[0] for r in rows)))
        texts = sorted({r[3] for r in rows} | {r[4] for r in rows})
        o.write("/// Latitud y longitud de cada aeropuerto, en el orden de `CODES`.\n")
        o.write("priv const PLACES: [f32; %d] = [\n" % (2 * len(rows)))
        for iata, lat, lon, _, _ in rows:
            o.write("    %.4f, %.4f // %s\n" % (lat, lon, iata))
        o.write("]\n\n/// Ciudad y país de cada aeropuerto, como índices de `name_text`.\n")
        o.write("priv const LABELS: [u16; %d] = [\n" % (2 * len(rows)))
        for iata, _, _, city, land in rows:
            o.write("    %d, %d // %s\n" % (texts.index(city), texts.index(land), iata))
        o.write("]\n\npriv fn name_text(id: u16) -> view str {\n    match id {\n")
        for i, t in enumerate(texts):
            o.write('        %d => "%s"\n' % (i, t))
        o.write('        _ => ""\n    }\n}\n')
    print(len(rows), "airports")


main()
