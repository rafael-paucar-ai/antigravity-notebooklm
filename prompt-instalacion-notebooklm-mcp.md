# Prompt de Instalación — NotebookLM MCP Server

## Repositorio oficial
**[github.com/teng-lin/notebooklm-py](https://github.com/teng-lin/notebooklm-py)**
- Autor: Teng Lin
- Paquete PyPI: `notebooklm-py`
- Ecosistema: **Python** (no Node.js)
- Proporciona: CLI (`notebooklm`) + MCP Server (`notebooklm-mcp`)

---

## PROMPT DE INSTALACIÓN

---

OBJETIVO: Integrar NotebookLM con el agente de código mediante MCP y dejarlo funcionando correctamente para que actúe como cerebro/repositorio de fuentes del sistema. Sigue estrictamente las fases en el orden indicado y consúltame antes de ejecutar cualquier acción que modifique archivos o el sistema.

---

### FASE A — INSTALACIÓN Y VERIFICACIÓN DEL ENTORNO
> **¿Qué ocurre aquí?** El agente instala el paquete Python necesario, registra la documentación interna del sistema (skill) y luego verifica que el entorno cumple los requisitos mínimos para continuar. Es la base que garantiza que el resto del proceso no falle.
>
> **¿Por qué es necesario?** `notebooklm-py` es el paquete que provee tanto el CLI como el servidor MCP. Sin él, no existe ningún ejecutable que conectar. El skill es la documentación interna que le permite al agente conocer los comandos, rutas y flujos exactos — sin él, el agente trabaja sin contexto real y comienza a cometer errores (rutas falsas, comandos inventados). Python ≥ 3.10 es el requisito mínimo del paquete; si el sistema tiene una versión anterior, los comandos fallarán silenciosamente.

**A1.** Instala el paquete `notebooklm-py` desde PyPI:

```bash
pip install notebooklm-py
```

Muestra la salida completa del comando. Si ya está instalado, actualízalo con:

```bash
pip install --upgrade notebooklm-py
```

**A2.** Instala el skill de documentación del agente:

```bash
notebooklm skill install
```

Este comando registra la documentación interna de `notebooklm-py` en el sistema del agente. Confirma que el skill quedó instalado correctamente.

**A3.** Detecta automáticamente el OS, shell y versión de Python activos. Confirma que Python es **≥ 3.10**.

**A4.** Verifica que el paquete está correctamente instalado y operativo:

```bash
notebooklm --version
```

Confirma la versión antes de continuar.

---

### FASE B — CONFIGURACIÓN DEL AGENTE DE CÓDIGO
> **¿Qué ocurre aquí?** El agente detecta en qué entorno está ejecutándose (Claude Code o Antigravity) y registra el MCP Server de NotebookLM en el archivo de configuración correspondiente. Este archivo le dice al agente qué servidores externos debe cargar al iniciarse y cómo conectarse a ellos.
>
> **¿Por qué es necesario?** Cada agente de código tiene su propio archivo de configuración MCP. Sin este registro, el agente no sabe que el servidor existe. El bloque JSON que se inyecta actúa como una "ficha de conexión": indica el ejecutable que debe lanzar (`notebooklm-mcp.exe`) y los parámetros de inicio. Es el puente entre el agente y NotebookLM.

**B1.** Detecta el entorno de ejecución y localiza el archivo de configuración MCP correspondiente:

- **Si el agente es Claude Code:** la configuración MCP está en:
  ```
  ~/.claude.json
  ```
  (clave `mcpServers` dentro del JSON raíz)

- **Si el agente es Antigravity:** la configuración MCP está en:
  ```
  ~/.gemini/antigravity/mcp_config.json
  ```
  (clave `mcpServers` dentro del JSON raíz)

Si el archivo no existe en ninguna de las rutas, créalo con un objeto JSON vacío `{}`. Determina la ruta exacta del ejecutable MCP con:

```bash
# Windows
where notebooklm-mcp

# Mac/Linux
which notebooklm-mcp
```

**B2.** Parsea y valida el JSON existente. Consúltame antes de escribir cualquier cambio. Luego inyecta el siguiente bloque dentro de `mcpServers`, reemplazando `<RUTA_DETECTADA>` con el resultado del comando anterior:

```json
"notebooklm-mcp-server": {
  "command": "<RUTA_DETECTADA>",
  "args": [],
  "env": {}
}
```

En Windows, la ruta incluye el ejecutable completo (ej. `C:\\Python\\Python313\\Scripts\\notebooklm-mcp.exe`). En Mac/Linux, la ruta es del tipo `/usr/local/bin/notebooklm-mcp`.

Verifica la sintaxis final del JSON antes de guardar.

**B3.** Reinicia el agente o recarga la configuración MCP según el entorno detectado, y confirma que el servidor aparece correctamente listado con estado **Connected**.

---

### FASE C — AUTENTICACIÓN EN NAVEGADOR
> **¿Qué ocurre aquí?** El sistema obtiene y almacena las credenciales de Google que le permitirán al agente operar NotebookLM en segundo plano de forma autónoma. Es un proceso de autorización que ocurre una sola vez.
>
> **¿Por qué es necesario?** NotebookLM es un servicio de Google que requiere autenticación. El login genera un conjunto de cookies de sesión que se guardan localmente en `~/.notebooklm/storage_state.json`. A partir de ese momento, el agente puede acceder a NotebookLM sin volver a pedir credenciales — incluso en sesiones futuras.
>
> **⚠️ Único paso manual:** Google OAuth requiere que un humano inicie sesión en el navegador. No puede automatizarse. Es el único momento en todo el proceso donde el estudiante debe actuar directamente.

**C1.** Antes de abrir el navegador, verifica si hay otra sesión de Google activa en Chrome. De ser así, indícame que debo cerrarla primero para evitar conflictos de cuenta.

**C2.** Indícame que debo abrir una terminal propia y ejecutar:

```bash
notebooklm login
```

Explícame claramente: este comando abrirá Chrome automáticamente con la página de login de Google. Una vez que haya iniciado sesión y vea la homepage de NotebookLM, debo regresar a esa terminal y presionar **ENTER**. Las credenciales quedarán guardadas en:

```
~/.notebooklm/storage_state.json
```

Espera a que yo confirme que completé este paso antes de continuar.

**C3.** Una vez que confirme que presioné ENTER, verifica que el login fue exitoso:

```bash
notebooklm auth check
```

El resultado debe mostrar `"status": "ok"` y `"sid_cookie": true`.

---

### FASE D — VERIFICACIÓN TÉCNICA, SMOKE TEST Y LISTADO DE HERRAMIENTAS
> **¿Qué ocurre aquí?** Se valida que la integración completa funciona de extremo a extremo: Agente → MCP Server → Credenciales → API de NotebookLM → respuesta real. Finalmente, se listan todas las herramientas disponibles para que el estudiante conozca exactamente qué puede hacer a partir de este momento.
>
> **¿Por qué es necesario?** Un servidor puede aparecer como "Connected" en la interfaz pero fallar al hacer llamadas reales (credenciales caducadas, permisos insuficientes, problemas de red). El Smoke Test es la prueba definitiva de que el sistema está listo para producción. El listado de herramientas es el inventario completo de capacidades desbloqueadas.

**D1.** Confirma que el servidor aparece como **"Connected"** en la interfaz del agente. Verifica el estado de autenticación:

```bash
notebooklm status
```

**D2.** Realiza un Smoke Test real: ejecuta una llamada para listar los notebooks actuales:

```bash
notebooklm list --json
```

Si no existen notebooks previos, crea uno de prueba:

```bash
notebooklm create "Notebook de prueba" --json
```

Confirma que devuelve un ID válido para verificar el flujo completo de extremo a extremo.

**D3.** Confirma que el archivo de configuración MCP del agente tiene el bloque de NotebookLM correctamente incluido y que todo está listo para producción.

**D4.** Lista y presenta **todas las herramientas disponibles** que el MCP Server de NotebookLM expone al agente. Obtén el listado completo desde la interfaz MCP del agente (sección "Manage MCP Servers" → notebooklm-mcp-server → lista de herramientas). Presenta el resultado en una tabla con dos columnas:

| Herramienta | Descripción breve |
|-------------|-------------------|
| (nombre)    | (qué hace)        |

El servidor expone **32 herramientas** en total. Si el conteo es diferente, indícalo como advertencia. Esta tabla es el inventario completo de capacidades que el estudiante tiene disponibles a partir de este momento.

---

### RESTRICCIONES GLOBALES

- Detener el flujo ante cualquier error antes de continuar.
- Validar cada fase antes de pasar a la siguiente.
- Mostrar logs de todos los comandos ejecutados.
- Consultar siempre antes de: edición de archivos de configuración o cualquier acción que modifique el sistema.
- En la Fase C, nunca ejecutar `notebooklm login` de forma autónoma — ese comando requiere interacción manual del usuario en su propia terminal. Solo indicarle qué debe hacer y esperar su confirmación.
- El éxito se define por: operatividad total del servidor MCP + Smoke Test exitoso + tabla completa de herramientas presentada al estudiante.
