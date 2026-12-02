# Especificación Técnica: 20 Variables para Sistemas de Nutrición de Precisión

*Consulta realizada a NotebookLM sobre el cuaderno "Planes Personalizados de Alimentación". Basado en fuentes de OMS, NIH/PMC, SciELO, arXiv y literatura científica peer-reviewed.*

---

## Grupo A — Variables Energéticas (La Base del Cálculo)

### 1. Gasto Energético Total (GET)
- **Criticidad:** Variable maestra de salida del sistema. Determina el balance calórico final.
- **Interrelación:** GET = TMB + Gasto por Actividad Física (AF) + Termogénesis Inducida por la Dieta (TID). Todas las demás variables energéticas la alimentan.

### 2. Tasa Metabólica Basal (TMB)
- **Criticidad:** Representa del 60% al 70% del GET en adultos sedentarios. Es la base de cualquier cálculo energético.
- **Interrelación:** Se estima con las ecuaciones de Harris-Benedict o Mifflin-St Jeor, integrando Peso, Talla, Edad y Sexo (#3, #5, #6).

### 3. Masa Libre de Grasa (MLG / Composición Corporal)
- **Criticidad:** El tejido magro es el determinante metabólico más importante del gasto en reposo.
- **Interrelación:** Medida via impedancia bioeléctrica (BIA) o antropometría. Permite ajustar la TMB (#2) y evitar sobreestimaciones en personas con sobrepeso.

### 4. Nivel de Actividad Física (PAL – Physical Activity Level)
- **Criticidad:** Puede variar el GET total entre un 25% y un 75% según el estilo de vida.
- **Interrelación:** Actúa como **multiplicador directo de la TMB** para obtener el requerimiento energético diario final.

### 5. Termogénesis Inducida por la Dieta (TID / TEF)
- **Criticidad:** Energía que el cuerpo gasta en digerir y metabolizar los alimentos (~10% del GET).
- **Interrelación:** Varía directamente según la distribución de macronutrientes (#9): Proteínas 20-30%, Carbohidratos 5-10%, Grasas 0-5%. Un plan alto en proteínas eleva la TID.

---

## Grupo B — Variables Biológicas Individuales

### 6. Etapa de la Vida (Life-Stage)
- **Criticidad:** Las necesidades de micro y macronutrientes cambian drásticamente a lo largo del ciclo vital.
- **Interrelación:** Condiciona los rangos de referencia de nutrientes (EAR, RNI, AI), ajusta las ecuaciones de TMB (#2) y determina micronutrientes críticos (#15).

### 7. Sexo Biológico
- **Criticidad:** Determina diferencias en composición corporal, producción hormonal y tasas metabólicas. Parámetro indispensable en todas las ecuaciones predictivas.
- **Interrelación:** Impacta en TMB (#2), requerimientos de micronutrientes (e.g. hierro en mujeres premenopáusicas) y en el estado fisiológico especial (#16).

### 8. Estado Fisiológico Especial (Hormonal)
- **Criticidad:** Embarazo, lactancia, menopausia o fase lútea del ciclo menstrual alteran el gasto basal.
- **Interrelación:** La fase lútea puede elevar la TMB hasta un 11.5-18%, requiriendo ajustes calóricos temporales. Interactúa con sexo (#7) y GET (#1).

### 9. Historia Clínica y Antecedentes
- **Criticidad:** Enfermedades crónicas (diabetes, HTA, dislipidemia), alergias e intolerancias alimentarias.
- **Interrelación:** Define las **restricciones de seguridad** del sistema y activa dietas terapéuticas específicas (ej. DASH, mediterránea, baja en FODMAPs). Condiciona la distribución de macronutrientes (#10) y micronutrientes (#15).

---

## Grupo C — Variables de Macronutrientes

### 10. Objetivo Metabólico Primario
- **Criticidad:** Pérdida de grasa (déficit calórico), ganancia muscular (superávit) o mantenimiento.
- **Interrelación:** Determina directamente la distribución de macronutrientes (#11) y el nivel proteico (#12). Un objetivo de pérdida de grasa prioriza proteínas altas para preservar masa magra (#3).

### 11. Distribución de Macronutrientes (AMDR)
- **Criticidad:** Rangos aceptables de ingesta: Proteínas 10-35%, Carbohidratos 45-75%, Grasas 15-30% del GET.
- **Interrelación:** Equilibra los principios de adecuación y balance nutricional. Interactúa con el objetivo metabólico (#10) y la TID (#5).

### 12. Proteína Dietética (Calidad y Saciación)
- **Criticidad:** Macronutriente con mayor índice de saciedad y el mayor efecto termogénico. Esencial para la reparación tisular.
- **Interrelación:** Potencia la TID (#5), mejora el control del apetito en restricción calórica (#19) y es clave en el objetivo de composición corporal (#10).

### 13. Carbohidratos Netos (Non-Fibre Carbohydrates)
- **Criticidad:** Total de carbohidratos menos la fibra. Impacta directamente la respuesta glucémica posprandial.
- **Interrelación:** Su gestión es más precisa que los carbohidratos totales para el control de glucosa (#14) y la saciedad (#19). Complementa la fibra dietética (#14).

### 14. Fibra Dietética
- **Criticidad:** Reduce la densidad energética, mejora la salud digestiva. Mínimo 25g/día en adultos (OMS).
- **Interrelación:** Inversamente relacionada con la ingesta calórica total y mejora el perfil de micronutrientes (#15) y el índice de saciedad (#19).

### 15. Calidad Lipídica (Saturadas vs. Insaturadas)
- **Criticidad:** Grasas saturadas < 10% del GET; grasas trans < 1%. Grasas insaturadas: cardioprotectoras.
- **Interrelación:** Influye en marcadores de salud cardiovascular (relacionado con historial clínico #9) y en la absorción de vitaminas liposolubles A, D, E y K (#16).

---

## Grupo D — Variables de Regulación y Respuesta

### 16. Micronutrientes de Salud Pública (Calcio, Vitamina D, Hierro, Yodo)
- **Criticidad:** Alta prevalencia de deficiencia global. Críticos para funciones óseas, inmunes y hematológicas.
- **Interrelación:** Sus requerimientos se ajustan por etapa de vida (#6) y sexo biológico (#7). Pueden requerir suplementación si la alimentación no los cubre.

### 17. Respuesta Glucémica Individual (CGM Data)
- **Criticidad:** Fluctuaciones de glucosa en sangre post-ingesta, medibles con sensores de monitoreo continuo (CGM).
- **Interrelación:** Provee datos en tiempo real para que la IA ajuste la carga glucémica individual de las comidas, complementando carbohidratos netos (#13) y saciedad (#19).

### 18. Índice de Saciación y Saciedad
- **Criticidad:** Capacidad de un alimento de inhibir el hambre durante y después de la ingesta. Dietas de baja densidad energética tienen mayor efecto saciante.
- **Interrelación:** Se potencia mediante proteínas (#12), fibra (#14) y volumen de agua en los alimentos. Reduce la probabilidad de abandono del plan.

---

## Grupo E — Variables de Contexto y Adherencia

### 19. Contexto Sociocultural y Asequibilidad
- **Criticidad:** Disponibilidad local de alimentos, ingresos económicos y tradiciones culturales. Un plan nutricionalmente perfecto fallará si no es viable culturalmente o económicamente.
- **Interrelación:** Es el pilar de la **adherencia a largo plazo**. Condiciona la selección de alimentos en todos los grupos de macronutrientes y micronutrientes.

### 20. Biomarcadores y Señales Fisiológicas Multimodales
- **Criticidad:** Datos como variabilidad de la frecuencia cardíaca (HRV), temperatura cutánea y conductancia de la piel (EDA), junto con wearables y CGM.
- **Interrelación:** Permiten a la IA modelar dinámicamente la relación entre ingesta y respuesta metabólica individual, conectando casi todas las variables anteriores en un loop de retroalimentación continua.

---

## Mapa de Interrelaciones (Resumen)

```
GET (#1)
 ├── TMB (#2) ← [Peso, Talla, Edad, Sexo (#7), MLG (#3)]
 ├── Actividad Física (#4) ← multiplica la TMB
 └── TID (#5) ← depende de la distribución de macronutrientes (#11)

OBJETIVO (#10)
 ├── Define distribución de macronutrientes (#11)
 │     ├── Proteínas (#12) → Saciedad (#18) + TID (#5)
 │     ├── Carbohidratos netos (#13) → Glucemia (#17)
 │     ├── Fibra (#14) → Saciedad (#18) + Micronutrientes (#16)
 │     └── Lípidos (#15) → Salud cardiovascular (#9)
 └── Ajustado por Variables Biológicas:
       ├── Etapa de vida (#6)
       ├── Sexo (#7)
       ├── Estado fisiológico (#8)
       └── Historia clínica (#9)

ADHERENCIA
 ├── Contexto Sociocultural (#19)
 ├── Saciedad (#18)
 └── Retroalimentación vía Biomarcadores (#20) → ajusta todo el sistema
```
