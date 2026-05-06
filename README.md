# Análisis de Ventas — TP Git, GitHub y Jira

**Cátedra:** Organización Empresarial  
**Institución:** Universidad Tecnológica Nacional — TUP (Modalidad a Distancia)  
**Año Lectivo:** 2026

---

## Integrantes del Equipo

| Rol                               | Nombre                | Responsabilidad                                        |
| --------------------------------- | --------------------- | ------------------------------------------------------ |
| P1 — Líder y Organizador (Hugo)   | Santiago Joaquin Diaz | Gobernanza del repositorio, estructura inicial, README |
| P2 — Desarrollador Técnico (Paco) | Santiago Joaquin Diaz | Script de análisis, procesamiento de datos, gráficos   |
| P3 — Revisor y QA (Luis)          | Santiago Joaquin Diaz | Peer review, documentación, cierre de Pull Requests    |

---

## Escenario Elegido

**Escenario B — Análisis de Ventas de una Pequeña Empresa**

El proyecto analiza un conjunto de datos simulados de ventas comerciales para generar indicadores básicos que permitan interpretar el desempeño de la empresa a lo largo del tiempo.

---

## Dataset Utilizado

Archivo: `datos/sales_sample_2024.csv`

Dataset de ventas diarias con los siguientes campos:

| Campo          | Descripción                      |
| -------------- | -------------------------------- |
| `id`           | Identificador único del registro |
| `sales_date`   | Fecha de la venta (YYYY-MM-DD)   |
| `sales_amount` | Monto total de ventas del día    |

Período cubierto: 01/01/2024 — 31/12/2024 (366 registros diarios). Datos ficticios de dominio público para uso educativo.  
Fuente: [gist.github.com/khanusama20](https://gist.github.com/khanusama20/ee33c2869dd5cf3cebdf020be1ca43f6)

---

## Estructura del Repositorio

```
tp-git-github-jira-ventas/
│
├── datos/
│   └── sales_sample_2024.csv   # Dataset de ventas diarias 2024
│
├── scripts/
│   └── analisis_ventas.py      # Script principal de análisis
│
├── resultados/
│   ├── evolucion_ventas.png              # Gráfico de evolución mensual
│   ├── distribucion_ventas_diarias.png   # Histograma de ventas diarias
│   └── resumen_indicadores.txt           # Indicadores exportados
│
├── README.md
└── .gitignore
```

---

## Instrucciones para Ejecutar el Script

### En Google Colab

```python
# 1. Clonar el repositorio
!git clone https://github.com/JoakuGit/tp-git-github-jira-ventas.git
%cd tp-git-github-jira-ventas

# 2. Instalar dependencias (ya incluidas en Colab)
# pandas, matplotlib — preinstaladas

# 3. Ejecutar el script
!python scripts/analisis_ventas.py
```

### En local

```bash
# Requiere Python 3.8+ con pandas y matplotlib
pip install pandas matplotlib
python scripts/analisis_ventas.py
```

El script genera los siguientes resultados en `/resultados`:

- `evolucion_ventas.png` — Gráfico de evolución mensual de ventas
- `resumen_indicadores.txt` — Indicadores clave del análisis

---

## Indicadores Calculados

- Ventas totales del período
- Promedio diario de ventas
- Día con mayor y menor venta
- Ventas totales por mes
- Mes con mayor facturación

---

## Trazabilidad con Jira

Los commits siguen el formato de Conventional Commits vinculados al proyecto Jira `OETPGIT`:
