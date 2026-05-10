import os
import math
import pandas as pd
from tabulate import tabulate

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def titulo(texto):
    linea = "=" * 80
    print(linea)
    print(f"{'ALIMENTOS Y CEREALES SA DE CV':^80}")
    print(f"{texto:^80}")
    print(linea)

PRODUCTOS = [
    (1,  "PIMIENTA ROJA",                              1680, 1820, 1890, 25),
    (2,  "CHILE CHILTEPIN",                            1020, 1105, 1147, 20),
    (3,  "CHILE JAPONES",                               550,  552,  554, 35),
    (4,  "ACEITE MANTEQUILLA",                          511,  517,  525, 25),
    (5,  "ACEITES CRISTAL",                             507,  509,  511, 30),
    (6,  "AVELLANA",                                    479,  481,  497, 39),
    (7,  "CORAZON DE NUEZ",                             324,  351,  364, 31),
    (8,  "ALMENDRA",                                    257,  287,  290, 35),
    (9,  "CHILE ANCHO",                                 221,  257,  257, 20),
    (10, "CLAVO",                                       225,  231,  252, 43),
    (11, "PIMIENTA NEGRA",                              220,  223,  238, 55),
    (12, "CHILE HUAJILLO",                              205,  229,  229, 37),
    (13, "PINA EN CUBOS",                               205,  223,  223, 35),
    (14, "CHARAL ENCHILADO",                            198,  205,  211, 25),
    (15, "CHILE SECO",                                  197,  207,  207, 26),
    (16, "PINA ENCHILADA",                              196,  199,  207, 33),
    (17, "DIOXIDO DE SILICIO",                          181,  188,  189, 34),
    (18, "MANZANILLA",                                  172,  181,  181, 45),
    (19, "PSYLLIUM",                                    134,  150,  153, 23),
    (20, "CIRUELA PASA",                                135,  142,  142, 25),
    (21, "CEBOLLA EN HOJUELA",                          120,  129,  143, 25),
    (22, "PEPITA DE CALABAZA",                          121,  132,  135, 35),
    (23, "AJO GRANULADO",                               123,  133,  133, 38),
    (24, "SAZONADOR PARA RES",                          125,  126,  126, 20),
    (25, "SAZONADOR CHILE LIMON",                       123,  125,  125, 25),
    (26, "MIEL DE ABEJA",                               116,  123,  125, 33),
    (27, "BENZOATO DE SODIO",                           116,  123,  123, 30),
    (28, "COLORANTES AMARILLO HUEVO",                   116,  117,  118, 22),
    (29, "PIMIENTA LIMON",                              108,  120,  120, 33),
    (30, "JAMAICA",                                     107,  117,  118, 13),
    (31, "ROMERO",                                      108,  113,  113, 50),
    (32, "AJO EN HOJUELA",                              104,  114,  115, 32),
    (33, "PIMIENTA NEGRA EN POLVO",                     102,  108,  120, 53),
    (34, "PAPRIKA ENTERA",                              104,  107,  110, 36),
    (35, "PULPA DE TAMARINDO",                          101,  115,  116, 36),
    (36, "COLORANTE NARANJA ROJIZO",                    104,  107,  111, 21),
    (37, "COMINO ENTERO",                                85,  108,  120, 31),
    (38, "COCO RALLADO",                                 95,   99,  107, 31),
    (39, "AJO EN POLVO",                                101,  101,  102, 38),
    (40, "MOLE ESPECIAL",                                98,   99,  101, 27),
    (41, "CALDO DE POLLO",                               99,   99,  100, 40),
    (42, "ACHIOTE",                                      92,   93,   93, 59),
    (43, "CHIA PREMIUM B/25K",                           90,   93,   95, 47),
    (44, "COMINO EN POLVO",                              81,   87,  105, 73),
    (45, "OREGANO",                                      87,   90,   95, 35),
    (46, "PIMIENTA LIMON (2)",                           88,   89,   90, 24),
    (47, "PREPARADO ALIMENTICIO BASE DE PIMENTON",       82,   87,   92, 45),
    (48, "ARANDANO",                                     77,   85,   85, 38),
    (49, "CEREAL ARITOS SABOR FRUTAS",                   75,   85,   85, 50),
    (50, "CEBOLLA EN POLVO",                             79,   81,   83, 25),
    (51, "CURCUMA EN POLVO",                             76,   81,   85, 42),
    (52, "CEREAL HOJUELA SABOR CHOCOLATE",               78,   79,   80, 45),
    (53, "CACAHUATE CON CASCARA",                        73,   77,   79, 45),
    (54, "ALMENDRA CONFITADA PASTEL",                    73,   77,   77, 57),
    (55, "HOJA DE MEJORANA",                             69,   75,   82, 25),
    (56, "JARABE DE ALPIREY",                            72,   75,   75, 15),
    (57, "CILANTRO",                                     65,   67,   69, 71),
    (58, "PAPA EN HOJUELA",                              60,   65,   72, 51),
    (59, "PAPRIKA EN POLVO",                             57,   67,   71, 43),
    (60, "HOJA DE TOMILLO",                              57,   60,   70, 35),
    (61, "FRIJOL CLARO",                                 57,   63,   66, 50),
    (62, "CACAHUATE FRITO",                              58,   64,   64, 37),
    (63, "ADOBO PARA PAPAS",                             58,   59,   63, 57),
    (64, "HOJA DE PEREJIL",                              53,   58,   60, 57),
    (65, "AJONJOLI",                                     55,   57,   59, 35),
    (66, "CHILE PIQUIN MOLIDO",                          56,   57,   57, 38),
    (67, "GRAGEA",                                       50,   53,   59, 39),
    (68, "REXAL",                                        51,   53,   55, 33),
    (69, "CACAHUATE BLANCO TOSTADO",                     50,   52,   54, 50),
    (70, "PIMIENTO ROJO",                                47,   50,   51, 23),
    (71, "PEPITA DE GIRASOL",                            48,   49,   49, 50),
    (72, "CEBOLLA MOLIDA MALLA 100 C/25K IMP",           44,   47,   51, 30),
    (73, "UVA PASA",                                     45,   48,   49, 50),
    (74, "CEREZA EN ALMIBAR SIN TALLO LOL-TUN",          44,   47,   47, 50),
    (75, "AJINOMOTO",                                    40,   42,   45, 33),
    (76, "ALBAHACA",                                     38,   40,   45, 30),
    (77, "LINAZA",                                       31,   33,   37, 57),
    (78, "ACIDO CITRICO",                                28,   31,   32, 30),
    (79, "ARROZ INTEGRAL",                               31,   33,   34, 45),
    (80, "AZUCAR MASCABADO 20B/500GMS",                  29,   30,   31, 25),
    (81, "LENTEJA",                                      25,   25,   33, 20),
    (82, "CANOLA",                                       27,   28,   28, 32),
    (83, "AZUCAR GLASS",                                 26,   28,   29, 37),
    (84, "PILONCILLO BLANCO",                            26,   26,   27, 21),
    (85, "CHICHARO VERDE MITADES",                       25,   26,   26, 29),
    (86, "SEMILLA DE GIRASOL",                           24,   25,   27,  0),
    (87, "VINAGRE DE MANZANA",                           23,   25,   25, 37),
    (88, "ALVERJON",                                     17,   25,   25, 34),
    (89, "VAINILLA",                                     20,   23,   25, 37),
    (90, "AZUCAR ESTANDAR",                              18,   19,   20, 30),
    (91, "FECULA DE MAIZ",                               18,   19,   20, 21),
    (92, "MAIZ PALOMERO MUSHROON",                       17,   18,   20, 25),
    (93, "AVENA LAMINADA",                               17,   18,   18, 29),
    (94, "MAIZ PALOMERO GOLD",                           16,   17,   19, 23),
    (95, "MIJO ROJO",                                    15,   16,   18, 25),
    (96, "BICARBONATO",                                  15,   17,   17, 30),
    (97, "MIJO BLANCO",                                  14,   15,   19, 37),
    (98, "CHICHARO VERDE ENTERO IMP B/45.36K",           14,   14,   15, 28),
    (99, "AVENA EN GRANO (PAJAROS) IMP B/25K",           14,   14,   15, 48),
    (100,"SAL DE MAR",                                   12,   13,   15, 38),
]

def visualizar_inventario():
    limpiar()
    titulo("INVENTARIO COMPLETO")
    print()

    filas = []
    for p in PRODUCTOS:
        pid, nombre, m1, m2, m3, disp = p
        filas.append([pid, nombre, f"{m1:,}", f"{m2:,}", f"{m3:,}", disp])

    df = pd.DataFrame(filas, columns=["ID", "ARTÍCULO", "Enero/26", "Febrero/26", "Marzo/26", "DISP."])

    print(tabulate(
        df,
        headers="keys",
        tablefmt="rounded_outline",
        showindex=False,
        colalign=("right", "left", "right", "right", "right", "right")
    ))

    print(f"\n  {'TOTAL CANTIDAD DISPONIBLE:':>55} {3600:>6}")
    print()
    input("  Presiona ENTER para volver al menu...")

def ejecutar_metodo_abc():
    limpiar()
    titulo("METODO ABC")
    print()

    filas = []
    for p in PRODUCTOS:
        pid, nombre, m1, m2, m3, disp = p
        cp = (m1 + m2 + m3) / 3
        if pid <= 15:
            clase = "A"
        elif pid <= 40:
            clase = "B"
        else:
            clase = "C"
        filas.append([nombre, f"${m1:,}", f"${m2:,}", f"${m3:,}", f"${cp:,.2f}", disp, clase])

    df = pd.DataFrame(filas, columns=["ARTÍCULOS", "Enero/26", "Febrero/26", "Marzo/26", "COSTO PROMEDIO", "CANT. DISPONIBLE", "CLASE"])

    print(tabulate(
        df,
        headers="keys",
        tablefmt="rounded_outline",
        showindex=False,
        colalign=("left", "right", "right", "right", "right", "right", "center")
    ))

    print(f"\n  {'TOTAL CANTIDAD DISPONIBLE:':>62} {3600:>6}")

    print()
    print(f"  {'─' * 55}")
    print(f"  {'CLASIFICACION POR PRECIO UNITARIO':^55}")
    print(f"  {'─' * 55}")

    abc = [
        ["METODO A", "15%",  "15.3",  "15"],
        ["METODO B", "25%",  "25.5",  "25"],
        ["METODO C", "60%",  "61.2",  "62"],
        ["TOTAL",   "100%", "102.0", "102"],
    ]
    df_abc = pd.DataFrame(abc, columns=["METODO", "PROPORCION", "VALOR", "ARTICULOS"])

    print(tabulate(
        df_abc,
        headers="keys",
        tablefmt="rounded_outline",
        showindex=False,
        colalign=("left", "right", "right", "right")
    ))
    print()
    input("  Presiona ENTER para volver al menu...")

def calcular_eoq():
    limpiar()
    titulo("METODO EOQ")
    print()
    print("  Alimentos y Cereales no tiene control de inventario de sus artículos,")
    print("  vende Condimentos y Especias y busca determinar el monto del pedido")
    print("  que reduzca el costo del inventario.")
    print()

    datos_eoq = [
        (1, "1,200", "$20.00", "$0.30", "$20",  "$180", "$200"),
        (2,   "600", "$20.00", "$0.30", "$40",  "$90",  "$130"),
        (3,   "400", "$20.00", "$0.30", "$60",  "$60",  "$120"),
        (4,   "300", "$20.00", "$0.30", "$80",  "$45",  "$125"),
        (5,   "200", "$20.00", "$0.30", "$100", "$30",  "$130"),
    ]

    df = pd.DataFrame(datos_eoq, columns=[
        "PEDIDO", "DEMANDA", "COSTO PEDIDO", "COSTO MANT.",
        "PED * CP", "DEM * CM/2", "CTO TOTAL (CTO P+M)"
    ])

    print(tabulate(
        df,
        headers="keys",
        tablefmt="rounded_outline",
        showindex=False,
        colalign=("right", "right", "right", "right", "right", "right", "right")
    ))
    print()

    D   = 1200
    S   = 20
    H   = 0.3
    EOQ = math.sqrt((2 * D * S) / H)
    pedidos = D / EOQ

    print("  La demanda (D) es de 1,200 unidades por año")
    print("  El costo por ordenar (S) es de $20.00")
    print("  El costo anual por mantener (H) por unidad es de $0.30")
    print()

    resumen = [
        ["D  (Demanda anual)",          f"{D:,} unidades/año"],
        ["S  (Costo de pedido)",         f"${S:,.2f}"],
        ["H  (Costo de mantenimiento)",  f"${H:,.2f}"],
        ["EOQ = SQRT(2*D*S/H)",          f"{EOQ:,.0f} unidades"],
        ["Número de pedidos (D / EOQ)",  f"{pedidos:,.0f} pedidos al año"],
    ]
    df_res = pd.DataFrame(resumen, columns=["CONCEPTO", "VALOR"])
    print(tabulate(
        df_res,
        headers="keys",
        tablefmt="rounded_outline",
        showindex=False,
        colalign=("left", "right")
    ))
    print()
    input("  Presiona ENTER para volver al menu...")

def calcular_punto_reorden():
    limpiar()
    titulo("PUNTO DE REORDEN")
    print()
    print("  PUNTO DE REORDEN")
    print("  ROP = d * L")
    print()
    print("  d: demanda anual / número de días hábiles en un año")
    print()
    print("       D")
    print("  d = ----")
    print("       DH")
    print()
    print("  La empresa tiene una demanda de 1,200 unidades y la compañía opera")
    print("  250 días de trabajo. En promedio la entrega de una orden toma 5 días")
    print("  de trabajo y la Compañía tiene una política de 3 días de stock de")
    print("  seguridad.")
    print()
    print("  Calcular el punto de reorden")
    print()

    D       = 1200
    DH      = 250
    L       = 5
    SS_dias = 3

    d          = D / DH
    unidades_L = d * L
    stock_seg  = d * SS_dias
    ROP        = unidades_L + stock_seg

    datos = [
        ["Demanda anual (D)",      f"{D:,}",    "unidades"],
        ["Días hábiles (DH)",      f"{DH:,}",   "días"],
        ["Tiempo de entrega (L)",  f"{L}",       "días"],
        ["Stock de seguridad",     f"{SS_dias}", "días"],
        ["d = D / DH",             f"{d:,.1f}",  "unidades por día"],
    ]
    df_datos = pd.DataFrame(datos, columns=["CONCEPTO", "VALOR", "UNIDAD"])
    print(tabulate(df_datos, headers="keys", tablefmt="rounded_outline",
                   showindex=False, colalign=("left", "right", "left")))
    print()

    calculos = [
        ["Demanda durante entrega  (d x L)",          f"{L} días",       f"{unidades_L:,.0f} unidades"],
        ["Stock de Seguridad       (d x días SS)",     f"{SS_dias} días", f"{stock_seg:,.1f} unidades"],
        ["ROP = demanda entrega + stock seguridad",    "─────────",       f"{ROP:,.1f} unidades"],
    ]
    df_calc = pd.DataFrame(calculos, columns=["CALCULO", "DIAS", "RESULTADO"])
    print(tabulate(df_calc, headers="keys", tablefmt="rounded_outline",
                   showindex=False, colalign=("left", "center", "right")))
    print()
    print(f"  >>> Cuando queden {ROP:,.1f} unidades en el inventario")
    print(f"      se tiene que realizar un nuevo pedido. <<<")
    print()
    input("  Presiona ENTER para volver al menu...")

def menu():
    while True:
        limpiar()
        print()
        print("  ╔══════════════════════════════════════════════════════╗")
        print("  ║         ALIMENTOS Y CEREALES SA DE CV                ║")
        print("  ║          SISTEMA DE GESTION DE INVENTARIO            ║")
        print("  ╠══════════════════════════════════════════════════════╣")
        print("  ║                                                      ║")
        print("  ║   1.  Visualizar inventario completo                 ║")
        print("  ║   2.  Ejecutar método ABC                            ║")
        print("  ║   3.  Calcular método EOQ                            ║")
        print("  ║   4.  Calcular punto de reorden                      ║")
        print("  ║   5.  Salir del programa                             ║")
        print("  ║                                                      ║")
        print("  ╚══════════════════════════════════════════════════════╝")
        print()
        opcion = input("  Selecciona una opción (1-5): ").strip()

        if opcion == "1":
            visualizar_inventario()
        elif opcion == "2":
            ejecutar_metodo_abc()
        elif opcion == "3":
            calcular_eoq()
        elif opcion == "4":
            calcular_punto_reorden()
        elif opcion == "5":
            limpiar()
            print()
            print("  Gracias por usar el sistema. Hasta luego!")
            print()
            break
        else:
            input("  Opción inválida. Presiona ENTER para continuar...")

if __name__ == "__main__":
    menu()