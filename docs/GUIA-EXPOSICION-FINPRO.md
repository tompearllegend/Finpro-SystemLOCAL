# Guía de sustentación: FINPRO Store

## Cómo usar esta guía

Esta guía sirve para preparar una exposición fluida. No memorices cada frase: comprende el flujo del sistema y explica con tus propias palabras. Practica primero el resumen de 60 segundos, luego la demostración de 8 a 10 minutos y finalmente las preguntas.

## 1. Resumen de 60 segundos

FINPRO Store es un sistema web para administrar una tienda de laptops. Centraliza el inventario, las ventas, los despachos, los usuarios y los informes. Cada equipo se registra con sus características y número de serie; luego puede pasar por stock, venta y despacho. El sistema usa React para la interfaz, Firebase Firestore para los datos y Firebase Functions para procesos automáticos, como informes por correo. También incluye control de roles, validación de seriales únicos, exportación de reportes y auditoría de inventario con Excel.

Para la tesis existe una maqueta local aislada. La empresa conserva una versión activa en producción. La maqueta usa Firebase Emulator Suite para que las pruebas no modifiquen la información real.

## 2. Problema y solución

### Problema atendido

- El control de laptops, seriales, stock, ventas y despachos puede dispersarse entre registros manuales o archivos Excel.
- Un serial duplicado afecta la trazabilidad de un equipo.
- Es difícil conocer rápidamente el stock, los movimientos y los responsables de una operación.
- Los reportes manuales consumen tiempo y pueden contener errores.

### Solución propuesta

FINPRO Store reúne la información en una sola aplicación. El personal registra equipos, consulta el inventario, procesa ventas y despachos, controla accesos por rol y genera informes. La información se actualiza en tiempo real cuando se usa Firebase.

## 3. Arquitectura explicada de forma simple

```text
PERSONAL DE LA TIENDA
        |
        v
FRONTEND: src/ (React + Vite)
Pantallas, formularios, tablas y botones
        |
        v
FIREBASE
Firestore: datos | Auth: autenticación | Emulator: pruebas locales
        |
        v
BACKEND: functions/ (Firebase Functions)
Procesos automáticos e informes programados
```

### Las dos versiones

| Versión | Uso |
| --- | --- |
| Producción | Está activa y la usa la empresa. No se modifica durante la tesis. |
| Maqueta local | Esta copia se usa para desarrollo, demostración y pruebas aisladas. |

### Qué significa frontend y backend

- `src/` es el frontend. Es lo que el usuario ve y utiliza en el navegador: login, tablas, formularios, botones e informes.
- `functions/` es el backend serverless. Es código que se ejecuta fuera del navegador para tareas automáticas o sensibles.
- Firebase es el servicio que almacena datos y conecta ambas capas.

## 4. Mapa de archivos principales

| Archivo o carpeta | Explicación para el jurado |
| --- | --- |
| `src/main.jsx` | Punto de entrada: inicia React y muestra la aplicación. |
| `src/App.jsx` | Núcleo del frontend: controla sesión, navegación, inventario, permisos y formularios. |
| `src/firebase.js` | Configura Firestore y Authentication. En localhost conecta con emuladores. |
| `src/services/api.js` | API interna actual para inventario: guardar, editar, eliminar, suscribirse y validar seriales. |
| `src/permissions.js` | Define permisos y roles base del sistema. |
| `src/components/RegistroVentasView.jsx` | Formulario de registro de equipos y validación visual de seriales. |
| `src/components/AlmacenTabla.jsx` | Consulta del stock y datos operativos. |
| `src/components/VentasView.jsx` | Consulta y gestión de ventas. |
| `src/components/DespachosView.jsx` | Salidas, lotes, comprobantes y reversión a stock. |
| `src/components/PanelInformes.jsx` | Panel de reportes y exportaciones. |
| `src/components/HojaReportes.jsx` | Auditoría de Excel frente al inventario digital. |
| `src/components/PanelGestionUsuarios.jsx` | Usuarios, roles y permisos. |
| `src/serviciosReportes.js` | Generación de PDF y envío de informes desde el frontend. |
| `functions/index.js` | Informes automáticos programados en Firebase Functions. |

## 5. Conceptos de código que debes saber explicar

### import

`import` trae código de otro archivo o librería para reutilizarlo. Ejemplo: importar `useState` permite guardar información que cambia en una pantalla; importar un componente permite mostrar una vista creada en otro archivo.

### const

`const` declara una variable cuyo nombre no se reasigna. Se usa para funciones, configuraciones y referencias. Ejemplo: `const db` representa la conexión de Firestore que utilizará la aplicación.

### function y return

Una `function` agrupa instrucciones para realizar una tarea. `return` devuelve el resultado. En React, una función de componente devuelve la interfaz que se mostrará en el navegador.

### if

`if` permite tomar decisiones. En FINPRO Store se usa, por ejemplo, para comprobar si una persona tiene permiso antes de mostrar una opción o realizar una acción.

### div

`div` es un contenedor visual de HTML. Sirve para agrupar elementos, aplicar estilos y organizar una pantalla.

### props

Las `props` son datos o funciones que un componente padre entrega a un componente hijo. Ejemplo: `App.jsx` entrega la lista de laptops a una tabla para que la muestre.

### useState

`useState` guarda datos que pueden cambiar y actualiza la pantalla cuando cambian. Ejemplos reales: `laptops`, `usuarioLogueado`, `pestanaActual`, `form` y `cargando`.

### useEffect

`useEffect` ejecuta una tarea cuando se carga una pantalla o cuando cambia un dato. En FINPRO Store se usa para suscribirse a Firestore, cargar usuarios y limpiar suscripciones al salir.

### map

`map` recorre una lista y crea un resultado por cada elemento. En React se usa para generar filas de una tabla a partir de la lista de laptops.

### async y await

`async` define una función que realiza una tarea que demora, como guardar en Firestore. `await` espera el resultado antes de continuar. Esto evita intentar mostrar éxito antes de que la base de datos termine la operación.

### onSnapshot

`onSnapshot` escucha cambios en Firestore en tiempo real. Si se registra o actualiza una laptop, la lista puede refrescarse sin recargar toda la página.

## 6. Módulos y cómo explicarlos

### Inicio de sesión y permisos

El sistema identifica al usuario y su rol. Los permisos determinan qué módulos puede ver y qué acciones puede ejecutar. Por ejemplo, no todos los usuarios pueden eliminar equipos, ver finanzas o administrar roles.

Frase sugerida: “El control de acceso se implementa por permisos. La interfaz adapta las opciones visibles según el rol del usuario; como mejora de seguridad, estas restricciones también deben estar respaldadas por reglas de Firestore.”

### Registro e inventario

Se registra una laptop con marca, modelo, procesador, RAM, almacenamiento, GPU, precios, serial, lote, imágenes y estado. El sistema puede registrar varios equipos de un mismo lote.

Frase sugerida: “Cada equipo tiene una ficha digital. Esto facilita saber qué equipo ingresó, cuál es su costo, cuál es su precio y en qué estado se encuentra.”

### Serial único

El serial se normaliza quitando espacios y usando mayúsculas. Se valida antes de guardar y también mientras el usuario escribe. Si el serial ya existe, se informa el error y se bloquea el guardado.

Frase sugerida: “La validación de seriales protege la trazabilidad. El sistema evita que dos registros representen accidentalmente al mismo equipo.”

### Ventas y almacén

Almacén permite consultar equipos disponibles. Ventas guarda datos comerciales como cliente, destino, pago, precio, costo y utilidad, de acuerdo con los permisos asignados.

### Despachos

Un despacho registra la salida de uno o varios equipos. Puede asignarse un precio total por lote o precios individuales. Se almacenan cliente, destino, responsables, fecha y comprobante. Si hubo un error, la salida puede revertirse y el equipo vuelve a stock.

### Informes y auditoría

Los informes resumen ingresos, ventas, stock y utilidad. Se exportan datos a PDF o Excel. La auditoría compara seriales de un Excel con Firestore e identifica coincidencias, faltantes y posibles errores de digitación.

## 7. Flujo operativo que debes demostrar

```text
1. Iniciar sesión
2. El sistema identifica rol y permisos
3. Registrar una laptop con serial y especificaciones
4. Validar que el serial no esté duplicado
5. Consultar el equipo en almacén o tabla general
6. Registrar venta o salida por despacho
7. Generar comprobante o revisar el historial
8. Consultar informe o exportar Excel/PDF
```

### Estados principales

- `STOCK`: equipo disponible.
- `VENDIDO`: equipo asociado a una venta.
- `SEGUNDA`: equipo clasificado como segunda mano.
- `DESPACHADO`: estado complementario de salida usado en el módulo de despachos.

Nota técnica: existe uso histórico de `ALMACEN` en algunos fragmentos. Para una mejora futura se debe unificar el catálogo definitivo de estados.

## 8. Guion de demostración: 8 a 10 minutos

### Minuto 0 a 1: presentación

“Buenos días. Mi proyecto se denomina FINPRO Store. Es un sistema web para gestionar inventario, ventas, despachos, usuarios e informes de una tienda de laptops. El objetivo es centralizar la trazabilidad de cada equipo desde su ingreso hasta su salida.”

### Minuto 1 a 2: problema y usuarios

“El sistema responde a la necesidad de controlar seriales, stock, ventas y despachos en una sola plataforma. Los usuarios tienen roles diferentes, por lo que cada uno accede solo a las funciones necesarias para su trabajo.”

### Minuto 2 a 3: arquitectura

“La interfaz está desarrollada con React y Vite. Los datos se gestionan con Firebase Firestore. Las funciones automáticas se ejecutan en Firebase Functions. Para esta sustentación uso una maqueta local conectada a Firebase Emulator Suite, por lo que no se alteran los datos de la empresa.”

### Minuto 3 a 5: registro e inventario

“Ahora registraré un equipo. Ingreso sus especificaciones, costo, precio, lote y número de serie. El serial se valida en tiempo real. Si existe otro equipo con el mismo serial, el sistema no permite guardar. Luego el equipo aparece en el inventario y puede consultarse mediante filtros.”

### Minuto 5 a 6: ventas y despacho

“Cuando se realiza una venta, se registra la información comercial. Desde despachos se puede seleccionar uno o varios equipos, registrar el cliente, destino y responsables, y generar un comprobante. La salida puede revertirse si se cometió un error, devolviendo el equipo a stock.”

### Minuto 6 a 7: informes y auditoría

“El módulo de informes permite analizar ingresos, ventas y stock. También exporta información a Excel o PDF. La auditoría compara el inventario digital con un archivo Excel y detecta coincidencias, faltantes o seriales similares.”

### Minuto 7 a 8: cierre

“Como resultado, el sistema ofrece centralización, trazabilidad por serial, control por roles y acceso a reportes. Como mejoras futuras se propone fortalecer reglas de seguridad, mover secretos a variables de entorno y completar la separación de capas del código.”

## 9. Preguntas probables del jurado

### ¿Por qué usaste React?

“Porque permite construir una interfaz por componentes reutilizables. Esto facilita separar pantallas como inventario, ventas, despachos e informes, y actualizar la interfaz cuando cambian los datos.”

### ¿Por qué usaste Firebase?

“Firestore permite almacenar datos en la nube y sincronizarlos en tiempo real. Firebase Functions permite ejecutar procesos automáticos sin administrar un servidor propio. Esto reduce la infraestructura necesaria para un sistema de este alcance.”

### ¿Cómo evitas seriales duplicados?

“Normalizo el serial, valido en el formulario, valido antes de guardar y cuento con una auditoría para detectar duplicados históricos. Como evolución de producción, recomiendo trasladar la validación definitiva a una Cloud Function o transacción protegida.”

### ¿Cómo proteges la información?

“El sistema maneja roles y permisos para limitar las acciones en la interfaz. Para una protección completa, las reglas de Firestore deben aplicar las mismas restricciones en la base de datos. Además, las claves deben mantenerse fuera del código mediante variables de entorno y secretos.”

### ¿Cómo trabajas sin afectar a la empresa?

“La empresa conserva su versión activa. Para la tesis trabajo con una copia local y Firebase Emulator Suite, que simula Firestore y Authentication en mi computadora. Por eso las pruebas no escriben en la base de datos productiva.”

### ¿Qué ocurre si una salida se registró por error?

“El módulo de despachos incluye reversión. Al revertir, se elimina la información operativa de la salida y el equipo retorna a estado STOCK.”

### ¿Cuál es la diferencia entre frontend y backend?

“El frontend es la interfaz que usa el personal, ubicada principalmente en `src`. El backend ejecuta procesos fuera del navegador; en este proyecto está representado por Firebase y la carpeta `functions`.”

## 10. Traducción de código a lenguaje simple

| Código o concepto | Traducción para explicar |
| --- | --- |
| `import` | Traigo una herramienta o componente ya creado para reutilizarlo. |
| `const` | Guardo una referencia o valor con un nombre. |
| `useState` | Guardo información que puede cambiar en pantalla. |
| `useEffect` | Ejecuto una tarea al cargar o al cambiar información. |
| `props` | Envío datos o funciones de un componente a otro. |
| `async/await` | Espero una tarea que tarda, por ejemplo guardar en la base de datos. |
| `onSnapshot` | Escucho cambios de Firestore en tiempo real. |
| `addDoc` | Creo un nuevo documento en Firestore. |
| `updateDoc` | Actualizo un documento existente. |
| `deleteDoc` | Elimino un documento autorizado. |
| `div` | Agrupo elementos visuales de una pantalla. |

## 11. Práctica de simulación

Practica estas preguntas sin leer la respuesta:

1. Explica FINPRO Store en un minuto.
2. Explica la diferencia entre `src/` y `functions/`.
3. Explica cómo funciona la validación del serial.
4. Explica cómo evitas modificar la versión de producción.
5. Explica qué sucede cuando se revierte un despacho.
6. Explica la diferencia entre Firestore y Firebase Functions.
7. Explica por qué existen roles y permisos.
8. Menciona dos mejoras futuras realistas.

Después de responder, evalúate con tres criterios: claridad, relación con el problema y sinceridad técnica. No intentes aparentar que una mejora propuesta ya está implementada.

## 12. Lista de verificación antes de exponer

- [ ] Puedo explicar el sistema en un minuto sin leer.
- [ ] Puedo ubicar `src/`, `functions/`, `App.jsx` y `firebase.js`.
- [ ] Sé explicar frontend, backend, Firestore y Emulator.
- [ ] Tengo datos de demostración en el emulador.
- [ ] Los emuladores locales están iniciados antes de abrir la maqueta.
- [ ] Practiqué el flujo: registro, inventario, despacho e informe.
- [ ] Sé explicar la validación de seriales.
- [ ] Sé mencionar limitaciones y mejoras sin ocultarlas.
- [ ] Tengo plan B: capturas o video por si falla la demostración.

## 13. Mensaje final para recordar

No necesitas explicar cada línea del código. Debes demostrar que entiendes el problema, el flujo de negocio, la arquitectura, los datos, la seguridad y las decisiones técnicas del sistema.
