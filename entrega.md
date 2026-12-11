# Entrega del examen — CI/CD

**Alumna:** Naira García Espigares  
**Curso:** 2º ASIR  
**Fecha:** 11/12/2026

## 1. Repositorio GitHub y copia en Drive

Repositorio del proyecto:

https://github.com/garciaespigaresnaira-cpu/examen

El proyecto utiliza Flask, PostgreSQL, Docker Compose, Caddy y GitHub Actions para automatizar la integración y el despliegue continuo.

Se ha realizado una copia de todos los materiales elaborados en la carpeta examenes de Google Drive, incluyendo el código fuente, el workflow, las capturas y el fichero entrega.md.
## 2. Última ejecución correcta del workflow

[Consultar ejecución en GitHub Actions](https://github.com/garciaespigaresnaira-cpu/examen/actions/runs/48774148535)

El workflow está formado por cinco etapas encadenadas mediante needs:

- Lint: Ruff y Hadolint.
- Test: ejecución de las pruebas con Pytest.
- Build: construcción y publicación de la imagen en GHCR.
- Scan: análisis de vulnerabilidades críticas mediante Trivy.
- Deploy: despliegue automático mediante SSH y comprobación HTTP 200.

![Pipeline correcto](docs/capturas/06-pipeline-arreglado.png)

## 3. Imagen publicada en GHCR

Imagen desplegada en producción:

`ghcr.io/garciaespigaresnaira-cpu/examen:ed75bfde5d7ecc24b738a279868980308fcaf193`

SHA completo del commit:

`ed75bfde5d7ecc24b738a279868980308fcaf193`

[Consultar imagen publicada en GHCR](https://github.com/users/garciaespigaresnaira-cpu/packages/container/package/examen)

Se ha comprobado mediante docker inspect y git rev-parse HEAD
que la etiqueta de la imagen desplegada coincide exactamente
con el SHA del commit.

![Imagen publicada](docs/capturas/07-ghcr.png)

## 4. Prueba de despliegue automático

Se realiza una modificación visible en la aplicación y se sube a la rama main.

GitHub Actions ejecuta las cinco etapas y despliega automáticamente la nueva versión en el VPS Sauron.

**Antes del cambio:**

![Aplicación antes](docs/capturas/01-antes.png)

**Ejecución del pipeline:**

![Despliegue automático](docs/capturas/03-despliegue-verde.png)

**Después del cambio:**

![Aplicación después](docs/capturas/02-despues.png)

URL de producción:

https://app.asircloud4asir.es/

Comprobación del estado del servicio:

https://app.asircloud4asir.es/health

![Estado del servicio](docs/capturas/08-health.png)

## 5. Prueba de bloqueo del pipeline

Se introduce intencionadamente una referencia a una variable inexistente en app.py para provocar un error F821 de Ruff.

Al fallar la etapa Lint, las etapas posteriores no se ejecutan gracias a las dependencias needs. La versión defectuosa no llega a producción.

**Pipeline con fallo:**

![Pipeline en rojo](docs/capturas/04-pipeline-rojo.png)

**Error detectado por Ruff:**

![Error Ruff](docs/capturas/05-error-ruff.png)

Posteriormente, se elimina la línea incorrecta y se realiza un nuevo commit en main.

**Pipeline corregido:**

![Pipeline restaurado](docs/capturas/06-pipeline-arreglado.png)

Esta prueba permite demostrar que el pipeline impide desplegar código que no supera las comprobaciones establecidas.
