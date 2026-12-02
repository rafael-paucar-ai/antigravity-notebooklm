# PRD: Generador Automático de Planes Personalizados de Alimentación

**Versión:** 1.0  
**Fecha:** 2026-05-15  
**Estado:** Borrador para revisión  
**Fuente de datos:** NotebookLM — Cuaderno "Planes Personalizados de Alimentación" (`3a8138fb`)

---

## 1. Resumen Ejecutivo

### Problema
La creación de planes de alimentación personalizados requiere la integración de múltiples variables clínicas y biológicas, lo que actualmente exige horas de trabajo de un nutricionista y limita la escalabilidad del servicio.

### Solución
Una aplicación web que, mediante un formulario inteligente, recoge los datos clave del usuario, aplica algoritmos nutricionales basados en evidencia científica (ecuaciones de Harris-Benedict, AMDR, OMS) y genera automáticamente un plan de alimentación personalizado, exportable como PDF profesional.

### Métricas de Éxito
- Tiempo de generación del plan: < 5 segundos tras envío del formulario.
- El PDF generado debe incluir al menos 7 días de plan con desayuno, almuerzo, cena y meriendas.
- Tasa de completitud del formulario: > 80% (los campos no obligatorios no deben crear fricción).

---

## 2. Usuarios Objetivo

| Perfil | Descripción |
|--------|-------------|
| **Nutricionistas / Dietistas** | Usan la herramienta para generar un primer borrador que luego ajustan clínicamente. |
| **Usuarios finales (pacientes)** | Personas que buscan un plan sin acceso inmediato a un profesional. |
| **Coaches de bienestar** | Profesionales fitness que necesitan planes orientados a composición corporal. |

---

## 3. Alcance del Producto (v1.0)

### ✅ Incluido en v1.0
- Formulario de captura de datos del usuario (multi-sección).
- Motor de cálculo nutricional basado en variables científicas.
- Generación del plan semanal (7 días, 4 tiempos de comida).
- Vista previa del plan en pantalla.
- Exportación del plan a PDF descargable.

### ❌ Excluido de v1.0 (roadmap futuro)
- Integración con wearables y CGM (biomarcadores en tiempo real).
- App móvil nativa.
- Tracking diario de adherencia.
- Base de datos de recetas con imágenes.
- Integración con IA conversacional (chatbot de ajuste).

---

## 4. Formulario de Entrada de Datos

El formulario se divide en **4 secciones** para reducir la carga cognitiva del usuario.

### Sección 1: Datos Biológicos Base *(Obligatoria)*

| Campo | Tipo | Validación | Variable |
|-------|------|------------|----------|
| Edad | Número entero | 5–99 años | Etapa de vida |
| Sexo biológico | Radio: Masculino / Femenino | Requerido | Sexo biológico |
| Peso actual | Decimal (kg) | 20–300 kg | TMB, MLG |
| Talla | Entero (cm) | 100–250 cm | TMB |
| Nivel de actividad física | Selector 5 opciones | Requerido | PAL |

**Opciones de Actividad Física (PAL):**
1. Sedentario → PAL: 1.2
2. Ligeramente activo (1-3 días/semana) → PAL: 1.375
3. Moderadamente activo (3-5 días/semana) → PAL: 1.55
4. Muy activo (6-7 días/semana) → PAL: 1.725
5. Extremadamente activo (atleta) → PAL: 1.9

### Sección 2: Objetivo y Composición Corporal *(Obligatoria)*

| Campo | Tipo | Validación | Variable |
|-------|------|------------|----------|
| Objetivo metabólico | Selector | Requerido | Objetivo |
| Porcentaje de grasa corporal estimado | Decimal (%) | 3–60% | MLG |
| Peso objetivo | Decimal (kg) | Opcional | Objetivo |
| Tiempo meta (semanas) | Número entero | 4–52 semanas | Déficit/superávit |

**Opciones de Objetivo:**
- 🔥 Pérdida de grasa (déficit: -400 kcal/día)
- 💪 Ganancia de masa muscular (superávit: +250 kcal/día)
- ⚖️ Mantenimiento de peso
- 🏥 Objetivo terapéutico (por condición clínica)

### Sección 3: Salud, Restricciones y Contexto *(Parcialmente Obligatoria)*

| Campo | Tipo | Variable |
|-------|------|----------|
| Condiciones de salud | Checkboxes | Historia clínica |
| Alergias e intolerancias | Checkboxes + texto libre | Historia clínica |
| Estado fisiológico especial | Radio | Estado fisiológico |
| Preferencias alimentarias | Checkboxes | Contexto sociocultural |
| Presupuesto semanal | Selector (Bajo/Medio/Alto) | Asequibilidad |

**Condiciones de salud disponibles:** Diabetes T1/T2 · Hipertensión · Dislipidemia · Hipotiroidismo · SII · Celíaca · Ninguna

**Estado fisiológico:** Embarazo (trimestre) · Lactancia · Menopausia · Ninguno

**Preferencias:** Omnívoro · Vegetariano · Vegano · Pescatariano · Keto · Mediterráneo

### Sección 4: Distribución de Comidas *(Opcional)*

| Campo | Tipo | Default | Variable |
|-------|------|---------|----------|
| Número de comidas al día | Selector (3/4/5) | 4 | Distribución de macros |
| Distribución calórica por comida | Sliders (%) | 25-15-35-25 | Distribución |
| Alimentos que no consume | Texto libre | Vacío | Contexto |
| Meta de fibra diaria | Número (g) | 25g | Fibra |

---

## 5. Motor de Cálculo Nutricional

### 5.1 Cálculo del GET

```
Ecuación de Mifflin-St Jeor (más precisa para obesidad):
  Hombre: TMB = (10 × kg) + (6.25 × cm) − (5 × edad) + 5
  Mujer:  TMB = (10 × kg) + (6.25 × cm) − (5 × edad) − 161

  GET = TMB × PAL

Ajuste por objetivo:
  Pérdida de grasa:   GET_ajustado = GET − 400 kcal
  Ganancia muscular:  GET_ajustado = GET + 250 kcal
  Mantenimiento:      GET_ajustado = GET
```

### 5.2 Distribución de Macronutrientes (AMDR)

| Objetivo | Proteínas | Carbohidratos | Grasas |
|----------|-----------|---------------|--------|
| Pérdida de grasa | 30–35% | 35–40% | 25–30% |
| Ganancia muscular | 25–30% | 45–50% | 20–25% |
| Mantenimiento | 20–25% | 45–55% | 25–30% |

*Conversión: Proteínas = 4 kcal/g · Carbohidratos = 4 kcal/g · Grasas = 9 kcal/g*

### 5.3 Ajustes Clínicos por Condición

| Condición | Ajuste al Plan |
|-----------|----------------|
| Diabetes T2 | Carbohidratos netos < 130g/día; IG bajo |
| Hipertensión | Dieta DASH; Sodio < 2.3g/día; aumentar K, Mg, Ca |
| Dislipidemia | Grasas saturadas < 7% GET; aumentar omega-3 |
| Embarazo 1T/2T/3T | +0/+340/+450 kcal; Folato 600µg/día |
| Menopausia | Calcio 1200mg/día; Vitamina D 800 UI/día |
| Celíaca | Eliminar gluten (trigo, cebada, centeno) |

---

## 6. Estructura del Plan Generado

El plan cubre **7 días** con los siguientes tiempos de comida:

```
Día N:
├── Desayuno
├── Media mañana (si aplica)
├── Almuerzo
├── Merienda (si aplica)
└── Cena

Por cada comida:
└── Alimento + Porción (g) + Kcal + Proteínas + Carbs + Grasas

Totales del día:
└── Kcal total | Proteínas (g) | Carbs (g) | Grasas (g) | Fibra (g)
```

---

## 7. Especificación del PDF Exportable

### Secciones del Documento

1. **Portada** — Nombre del plan, fecha, datos del usuario.
2. **Resumen de Perfil Nutricional** — GET, TMB, macros objetivo, perfil clínico.
3. **Plan Semanal Detallado (7 días)** — Tabla por día con comidas y valores nutricionales.
4. **Tabla Resumen Semanal** — Promedios de macros y micronutrientes clave.
5. **Recomendaciones Generales** — Tips personalizados por condición y objetivo.
6. **Disclaimer Legal** — "Este plan es orientativo y no reemplaza la consulta con un profesional de la salud."

### Specs de Diseño
- Tamaño: A4 portrait
- Paleta: verde/azul oscuro (imagen de salud)
- Fuente: Roboto / Inter
- Generación: client-side con `jsPDF` + `html2canvas`

---

## 8. Arquitectura Técnica Sugerida (v1.0)

```
Frontend (HTML + CSS + Vanilla JS)
├── Formulario multi-sección con validación en tiempo real
├── Motor de cálculo (JavaScript puro — sin backend)
├── Vista previa del plan (renderizado HTML)
└── Exportación PDF (jsPDF + html2canvas)

Base de datos de alimentos
└── JSON local (~300 alimentos) con:
    nombre · kcal/100g · proteínas · carbs · grasas · fibra
```

> **Sin backend en v1.0** (100% client-side para máxima privacidad del usuario).

---

## 9. Criterios de Aceptación

| ID | Criterio | Prioridad |
|----|----------|-----------|
| AC-01 | El GET se calcula en tiempo real al cambiar peso/talla/actividad | Alta |
| AC-02 | El plan generado cumple ±5% del GET objetivo | Alta |
| AC-03 | El PDF descarga correctamente en Chrome, Firefox y Edge | Alta |
| AC-04 | Las condiciones clínicas modifican automáticamente el plan | Alta |
| AC-05 | El formulario es completable en < 3 minutos | Media |
| AC-06 | El diseño es responsive y usable en móvil | Media |
| AC-07 | El plan no repite alimentos más de 3 veces en la semana | Media |
| AC-08 | Advertencia si GET < 1200 kcal (♀) o < 1500 kcal (♂) | Alta |

---

## 10. Roadmap de Versiones

| Versión | Funcionalidades | Timeframe |
|---------|----------------|-----------|
| **v1.0** | Formulario + Motor de cálculo + PDF export | Semana 1–2 |
| **v1.1** | Base de datos ampliada (600+) + búsqueda de alimentos | Semana 3–4 |
| **v2.0** | Backend + persistencia + cuenta de usuario | Mes 2 |
| **v2.1** | Integración con wearables (Apple Health, Google Fit) | Mes 3 |
| **v3.0** | IA conversacional + biomarcadores CGM | Mes 4–6 |

---

## 11. Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|-------------|---------|------------|
| Base de datos no cubre alimentos locales | Media | Alto | Campo "agregar alimento personalizado" desde v1.0 |
| PDF no renderiza igual en todos los navegadores | Baja | Alto | Fallback a `window.print()` |
| Datos incorrectos del usuario | Alta | Medio | Validación por rango + alertas visuales |
| Interpretación médica del plan | Alta | Alto | Disclaimer prominente en formulario y en PDF |
