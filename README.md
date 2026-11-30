# Diseño del sistema — Gym Tracker

## 1. Problema

Actualmente el registro y análisis de entrenamiento se hace en Excel de forma manual. Los puntos de mayor fricción son:

- Calcular el RM (repetición máxima) y los porcentajes/pesos correspondientes según la semana del mesociclo.
- Mover manualmente los datos de la semana pico a otra tabla para poder comparar el histórico.
- La semana 4 (semana pico) concentra la mayor cantidad de trabajo manual.

El objetivo del sistema es automatizar estos cálculos y eliminar la necesidad de mover datos "a mano" entre tablas.

## 2. Contexto del dominio

- Un **mesociclo** dura 5 semanas.
- Progresión de intensidad (RIR) por semana:
  - Semana 1: RIR 3
  - Semana 2: RIR 2
  - Semana 3: RIR 1
  - Semana 4: fallo / RIR 0 — **semana pico**
  - Semana 5: descarga — una serie menos por ejercicio, al 70% del peso original
- Esta progresión es **fija y predecible** según el número de semana, por lo que no se almacena: se calcula en código a partir de `numero_semana`.
- El **ejercicio brújula** es el ejercicio de referencia que se usa para medir el progreso histórico. Puede haber varios ejercicios marcados como brújula al mismo tiempo (por ejemplo, uno para tren superior y otro para tren inferior), sin restricción de unicidad.

## 3. Modelo de datos

### Ejercicio
| Atributo | Tipo | Notas |
|---|---|---|
| id | PK | |
| nombre | texto | |
| músculo | texto | |
| es_brujula | booleano | Vive aquí porque es una característica fija del ejercicio, no de una serie ni de un mesociclo. Persiste en BD para sobrevivir a reinicios del sistema. |

### Mesociclo
| Atributo | Tipo | Notas |
|---|---|---|
| id | PK | |
| fecha_inicio | fecha | |
| fecha_fin | fecha | |

### Día de entrenamiento
| Atributo | Tipo | Notas |
|---|---|---|
| id | PK | |
| mesociclo_id | FK → Mesociclo | Un mesociclo tiene muchos días de entrenamiento (1:N) |
| fecha | fecha | |
| numero_semana | entero | Vive aquí (no en una entidad "Semana" separada) porque la intensidad de cada semana se deriva por código, no se almacena |

### Serie
| Atributo | Tipo | Notas |
|---|---|---|
| id | PK | |
| dia_id | FK → Día de entrenamiento | Un día tiene muchas series (1:N) |
| ejercicio_id | FK → Ejercicio | Un ejercicio aparece en muchas series (1:N) |
| num_serie | entero | |
| peso | numérico | |
| repeticiones | entero | |
| rir | entero | |

**Relaciones:** Mesociclo (1) → (N) Día de entrenamiento (1) → (N) Serie (N) → (1) Ejercicio

**Entidades descartadas conscientemente:**
- *Semana* como tabla: se disuelve en el atributo `numero_semana` + una función que deriva la intensidad.
- *Histórico de semanas pico* como tabla aparte: se deriva consultando `Día de entrenamiento` filtrado por `numero_semana = 4`, en vez de duplicar datos.
- *RM* como atributo almacenado: se calcula en tiempo real (ver sección 4), porque es un valor que debe reflejar siempre el progreso más reciente.

## 4. Reglas de negocio — Cálculos

### 4.1 Cálculo del RM (1RM)

- Se calcula con la **fórmula de Epley**.
- Se toma **únicamente la primera serie** del ejercicio brújula (es la serie con menos fatiga acumulada, el dato más representativo del máximo real).
- Se toma **únicamente de la semana 4** (semana pico) del mesociclo, ya que es la única semana donde se entrena a fallo/RIR 0; las demás semanas tienen reservas de esfuerzo que distorsionarían la estimación.
- Se recalcula **al vuelo** (no se almacena), para que siempre refleje el mesociclo más reciente sin necesidad de actualizarlo manualmente.

> RM = Epley(peso, repeticiones) de la primera serie del ejercicio brújula en la semana 4 del mesociclo correspondiente.

### 4.2 Cálculo de peso objetivo por rango de reps

Caso de uso real: "¿cuánto peso necesito para sacar 6-8 reps a cierto RIR?"

Tabla de referencia %RM ↔ reps/RIR: es **conocimiento fijo del dominio** (no cambia con el tiempo ni con el usuario), por lo que vive como estructura de datos en código (ej. diccionario), no como entidad en base de datos.

Flujo de cálculo (3 pasos):

1. Consultar la tabla de referencia fija con el rango de reps objetivo + RIR → se obtiene un **porcentaje de RM**.
2. Obtener el **RM actual** del ejercicio brújula correspondiente (sección 4.1).
3. Calcular el peso objetivo:

> peso_objetivo = RM × porcentaje

Lo único que cambia mesociclo a mesociclo es el RM (el insumo dinámico); la tabla de referencia y su lógica se mantienen fijas.

5. Diseño de la API 

9 end points fundamentales

1. Crear mesociclo
2. Saber el mesociclo actual
3. Crear Dia de entreno
4. Crear ejercicios 
5. Leer ejercicios
6. Crear Serie
7. Sacar RM
8. Sacar % pesos ejercicios brújula
9. Comparar con semanas pasadas los ejercicios brújula


## 5. Pendiente / próximos pasos

- Diseño del dashboard (gráfica de evolución del RM, comparación entre mesociclos, volumen semanal).
- Definición de tipos de dato exactos y validaciones (obligatoriedad de campos, rangos válidos de RIR, etc.).
