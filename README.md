# ChickenBuy

ChickenBuy es un MVP Flask para pollerías pequeñas y medianas. Registra ventas, mermas e inventario y calcula días de stock y recomendaciones de compra. El alcance se limita a recomendaciones; no ejecuta compras a proveedores.

## Arquitectura

- **Models**: entidades SQLAlchemy y relaciones.
- **Repositories**: acceso persistente a datos.
- **Services**: reglas de negocio, cálculos, autenticación y RBAC.
- **Controllers**: endpoints HTTP y vistas Jinja2.
- **Templates/Static**: interfaz web mínima.
- **SQLite**: persistencia local.

La separación sigue la especificación: controladores delgados, lógica de negocio en servicios y persistencia en repositorios. La especificación exige Flask + SQLAlchemy, autenticación por sesión, RBAC, API REST, UI Jinja2 y pytest.

## Requisitos

- Python 3.10+
- pip

## Instalación

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuración

Copia `.env.example` como `.env` y cambia `SECRET_KEY` para un entorno real.

```bash
copy .env.example .env
```

La aplicación usa una clave de desarrollo solo como fallback; no debe utilizarse en producción.

## Base de datos y seed

```bash
python seed.py
```

El seed crea usuarios, productos, inventario, configuraciones de reposición y datos históricos representativos.

Usuarios de desarrollo (solo para este entorno de demostración):

| Rol | Usuario | Contraseña |
|---|---|---|
| POLLERIA_MANAGER | manager@example.test | La muestra `seed.py` imprime una contraseña generada en cada ejecución. |
| INVENTORY_MANAGER | inventory@example.test | Usa la misma contraseña generada en esa ejecución. |
| PURCHASING_MANAGER | purchasing@example.test | Usa la misma contraseña generada en esa ejecución. |

También puedes definir `SEED_PASSWORD` antes de ejecutar `python seed.py` para usar una contraseña de desarrollo que elijas.

## Ejecutar

```bash
python run.py
```

Abre `http://127.0.0.1:5000`.

## API principal

- `POST /login`
- `POST /logout`
- `POST /sales`
- `POST /waste`
- `GET /inventory`
- `GET /recommendations/<product_id>`

La especificación exige estas rutas y respuestas JSON consistentes con validación, autenticación, RBAC y sin exposición de contraseñas.

Para las operaciones JSON que cambian estado (`POST /sales`, `POST /waste`) envía el token de sesión en el header `X-CSRF-Token`.

## Roles

- **POLLERIA_MANAGER**: registra ventas, registra mermas y puede consultar inventario relevante.
- **INVENTORY_MANAGER**: consulta inventario, stock, riesgo y días de stock.
- **PURCHASING_MANAGER**: genera y consulta recomendaciones de compra.

El RBAC y la validación deben funcionar también con solicitudes directas a la API, no solo por ocultamiento de enlaces en la UI.

## Fórmulas de negocio

**Consumo diario medio**

`(ventas + merma) / días del período`

**Días de stock**

`inventario actual / consumo diario medio`

**Compra recomendada**

`max(0, (consumo diario medio × días de reposición + stock de seguridad) - inventario actual)`

Las ventas y la merma alimentan conjuntamente el consumo. Con consumo 0, los días de stock se representan como no disponibles y la recomendación es 0 salvo que una regla de stock mínimo lo exija.

## Consistencia de inventario

Una venta o merma válida disminuye inventario y guarda su historial dentro de la misma transacción. Si algo falla, se hace rollback y el inventario no queda parcialmente modificado. El inventario nunca puede quedar negativo.

## Pruebas

```bash
pytest -q
```

La suite cubre autenticación, autorización, ventas, mermas, análisis, recomendaciones, validaciones y casos de inventario.

## Limitaciones deliberadas del MVP

No incluye comparación de precios de proveedores, gestión de proveedores, logística, pagos, crédito, compras automáticas ni forecasting avanzado. Estas exclusiones forman parte del alcance del proyecto fuente.

## PythonAnywhere

El despliegue puede adaptarse a PythonAnywhere usando el WSGI de `run.py`/`app`. Para producción usa una `SECRET_KEY` segura y una base persistente configurada explícitamente.
