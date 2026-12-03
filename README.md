# Leonidas Store

Sistema web para gestionar inventario, ventas, despachos e informes de una tienda de laptops. Este repositorio es una copia de trabajo local para desarrollo, documentación y maqueta de tesis.

> Esta copia debe operar sin afectar la versión activa de la empresa ni su proyecto Firebase de producción.

## Dos versiones del sistema

El proyecto tiene dos contextos claramente diferenciados:

| Versión | Propósito | Regla de uso |
| --- | --- | --- |
| **Producción** | Versión activa utilizada por la empresa. | No debe modificarse, desplegarse ni usar sus datos desde esta copia. |
| **Maqueta local de tesis** | Esta carpeta de trabajo, destinada a desarrollo, pruebas, documentación y demostración académica. | Se ejecuta con Firebase Emulator Suite para mantener los datos aislados. |

`src/` corresponde al **frontend**: la aplicación React que se ejecuta en el navegador. `functions/` corresponde al **backend serverless**: Firebase Functions que se ejecutan fuera del navegador para procesos automáticos o sensibles.

## Objetivo

Centralizar el registro y seguimiento de cada equipo desde el ingreso a inventario hasta la venta o despacho. El sistema conserva especificaciones, número de serie, precios, imágenes, cliente y movimientos operativos.

## Funcionalidades

- Registro de laptops con marca, modelo, procesador, RAM, almacenamiento, GPU, precios, lote, imágenes y estado.
- Inventario con búsqueda, filtros, paginación, edición y validación de seriales únicos.
- Gestión de equipos en stock, vendidos y de segunda mano.
- Registro de ventas, clientes, destinos y métodos de pago.
- Módulos de almacén, despachos, informes y reporte diario.
- Escaneo de códigos mediante cámara.
- Generación de PDF, exportación de información y reportes diarios.
- Gestión de usuarios, roles y permisos.

## Arquitectura

```text
Usuario
  │
  ▼
Frontend React + Vite (`src/`)
  ├── Firebase Authentication
  ├── Cloud Firestore
  ├── Cloudinary (imágenes)
  ├── EmailJS y Google Apps Script
  └── Firebase Functions (informes automáticos)
```

El frontend se ejecuta en el navegador. Firestore es la base de datos y canal de sincronización. La carpeta `functions/` contiene el backend serverless para tareas automáticas, como el envío de informes por correo.

Durante el desarrollo local, `src/firebase.js` detecta `localhost` y conecta Firestore y Authentication a los emuladores locales. Por ello, el navegador no debe realizar operaciones contra Firestore ni Auth de producción mientras se use la URL local.

## Tecnologías

| Área | Tecnología |
| --- | --- |
| Interfaz | React 19, Vite, CSS, Lucide React |
| Datos y autenticación | Firebase Cloud Firestore y Firebase Authentication |
| Backend | Firebase Functions, Node.js |
| Imágenes | Cloudinary |
| Correo | EmailJS y Nodemailer |
| Informes | Chart.js, jsPDF, html2canvas |
| Excel | ExcelJS, SheetJS |
| Escaneo | html5-qrcode |

## Estructura del repositorio

```text
Leonidas-Store-main/
├── src/                         # FRONTEND: React ejecutado en el navegador
│   ├── assets/                  # Recursos visuales
│   ├── components/              # Inventario, ventas, reportes y usuarios
│   ├── constants/               # Catálogos y configuración
│   ├── services/                # Firebase y servicios externos
│   ├── utils/                   # PDF y otras utilidades
│   ├── App.jsx                  # Navegación y lógica principal
│   ├── firebase.js              # Inicialización de Firebase
│   └── permissions.js           # Roles y permisos base
├── functions/                   # BACKEND: Firebase Functions ejecutadas en servidor
├── docs/                        # Documentación complementaria
├── public/                      # Recursos públicos
├── firebase.json                # Configuración Firebase
└── package.json                 # Dependencias y comandos
```

## Módulos

| Módulo | Responsabilidad |
| --- | --- |
| Tabla general | Consulta, filtros y administración del inventario. |
| Registro | Ingreso de equipos y especificaciones técnicas. |
| Almacén | Consulta de stock y datos operativos. |
| Ventas | Gestión de equipos vendidos y datos comerciales. |
| Despachos | Registro y seguimiento de salidas. |
| Informes | Resúmenes, métricas y reportes diarios. |
| Gestión de usuarios | Usuarios, roles y permisos. |

## Modelo de datos

| Colección Firestore | Información |
| --- | --- |
| `inventario` | Equipos, seriales, especificaciones, precios, estado, imágenes y movimientos. |
| `usuarios` | Usuarios, rol, estado y permisos individuales. |
| `roles` | Roles configurables y sus permisos. |
| `registrosRapidos` | Registros operativos rápidos. |

Un equipo puede incluir: `marca`, `modelo`, `serial`, `procesador`, `generacion`, `ram`, `almacenamiento`, `gpu`, `precio`, `precio_costo`, `estado`, `cliente`, `destino`, `pago`, `fecha`, `fecha_venta`, `lote`, `comentario` e `imagenes`.

## Roles iniciales

| Rol | Alcance |
| --- | --- |
| `super_admin` | Acceso total y gestión de usuarios, roles e inventario. |
| `admin_2` | Administración operativa, inventario, ventas e informes financieros. |
| `administrador_ventas` | Consulta de inventario, almacén, ventas, informes y finanzas. |
| `vendedor` | Registro y actualización operativa de ventas. |

Los permisos se definen en `src/permissions.js` y pueden complementarse por usuario en Firestore.

## Ejecución local

### Requisitos

- Node.js 20 o superior recomendado.
- npm 10 o superior recomendado.

### Instalar dependencias

```powershell
npm install
```

### Iniciar la interfaz

```powershell
npm run dev
```

Abre la URL que Vite mostrará en la terminal, normalmente `http://localhost:5173/`.

### Iniciar Firebase Emulator Suite

En otra terminal, desde la raíz del proyecto, inicia los emuladores:

```powershell
npx firebase emulators:start
```

La configuración de `firebase.json` define estos puertos locales:

| Servicio | Puerto |
| --- | --- |
| Firestore Emulator | `8080` |
| Authentication Emulator | `9099` |
| Functions Emulator | `5001` |
| Hosting Emulator | `5000` |
| Emulator UI | Puerto asignado por Firebase CLI al iniciar |

Al abrir la aplicación mediante Vite en `localhost`, `src/firebase.js` conecta automáticamente:

- Firestore a `127.0.0.1:8080`.
- Firebase Authentication a `127.0.0.1:9099`.

Si los emuladores no están iniciados, estas funciones locales no podrán consultar ni guardar datos. Esto evita que la maqueta pase a usar Firestore de producción como alternativa.

### Comandos disponibles

```powershell
npm run dev      # Inicia el entorno local
npm run build    # Genera la compilación en dist/
npm run preview  # Visualiza localmente la compilación
npm run lint     # Ejecuta las reglas de calidad de código
```

`npm run dev` no publica código. Firebase solo recibe un despliegue si se ejecuta explícitamente `firebase deploy`.

## Modo maqueta local y protección de producción

La maqueta ya usa Firebase Emulator Suite cuando se abre desde `localhost`. Firestore y Authentication quedan aislados de la versión activa de la empresa mediante los puertos configurados en `firebase.json`.

Reglas de trabajo:

1. Ejecutar los emuladores antes de realizar pruebas que lean o escriban datos.
2. Usar `npm run dev` solo para la maqueta local.
3. No ejecutar `firebase deploy` desde esta copia.
4. No cambiar la configuración para apuntar a producción durante las pruebas de tesis.
5. Mantener bloqueados o simulados los envíos externos a Cloudinary, EmailJS y Google Sheets cuando se realicen pruebas de prueba.

El Emulator Suite protege Firestore y Authentication. Las integraciones externas requieren su propio modo maqueta para quedar completamente aisladas.

## Seguridad y configuración

Las contraseñas, claves privadas, tokens y correos de servicio no deben mantenerse en el código fuente ni en el repositorio. Deben gestionarse mediante variables de entorno y secretos de Firebase.

```text
.env.example     # Plantilla pública sin secretos
.env.local       # Valores locales; debe figurar en .gitignore
```

Ejemplo de configuración para una futura maqueta local:

```env
VITE_APP_MODE=mock
VITE_USE_FIREBASE_EMULATOR=true
VITE_FIREBASE_API_KEY=
VITE_FIREBASE_AUTH_DOMAIN=
VITE_FIREBASE_PROJECT_ID=
```

Las credenciales de correo de las funciones deben configurarse como secretos, nunca dentro de `functions/index.js`.

## Backend serverless

Las funciones de `functions/` generan y envían informes diarios de inventario y ventas. Están configuradas para ejecutarse de lunes a sábado a las 22:00, zona horaria `America/Lima`. No se ejecutan con `npm run dev`; solamente cambian si se despliegan de forma explícita.

## Documentación de tesis sugerida

El directorio `docs/` puede incorporar:

- Diagrama de arquitectura.
- Casos de uso por rol.
- Modelo de datos Firestore.
- Requisitos funcionales y no funcionales.
- Manual de usuario y manual técnico.
- Plan de pruebas y evidencias.
- Política de seriales únicos, ya disponible en `docs/SERIAL-UNICO.md`.

## Arquitectura limpia: estado y siguiente etapa

La separación física actual es:

```text
src/        Frontend React
functions/  Backend serverless con Firebase Functions
```

Dentro de `src/` todavía existe acoplamiento entre la interfaz, la lógica de negocio y llamadas directas a Firestore, especialmente en `App.jsx`. La próxima refactorización separará esas responsabilidades sin eliminar funcionalidades:

```text
src/
├── presentation/       # Pantallas, componentes y estilos
├── application/        # Hooks y servicios de casos de uso
├── infrastructure/     # Cliente Firebase, repositorios e integraciones
├── domain/             # Reglas de negocio, permisos y modelos
└── app/                # Composición y navegación principal
```

Esta es una arquitectura objetivo propuesta; aún no reemplaza la estructura actual de `src/`.

## Próximos pasos técnicos

1. Extraer las llamadas Firestore directas de `App.jsx` hacia servicios y repositorios internos.
2. Separar gradualmente la lógica de `App.jsx` en presentación, aplicación, infraestructura y dominio.
3. Sustituir configuraciones sensibles por variables de entorno y secretos.
4. Crear un modo maqueta también para Cloudinary, EmailJS y Google Sheets.
5. Completar diagramas, requisitos, pruebas y manuales de la tesis.
