"""Genera una copia corregida del Capítulo IV de la tesis FINPRO Store.

El archivo de origen no se modifica. La salida se crea en docs/.
"""

from pathlib import Path
import shutil
import sys

TOOLS = Path(__file__).resolve().parents[1] / ".docx-tools"
sys.path.insert(0, str(TOOLS))

from docx import Document

SOURCE = Path(r"C:\Users\ELY\Downloads\PROYECTO DE INNOVACION & MEJORA NIVEL PROFESIONAL TECNICO CAP 4.docx")
OUTPUT = Path(__file__).resolve().parents[1] / "docs" / "PROYECTO-INNOVACION-MEJORA-FINPRO-REVISION-TECNICA.docx"


def replace_paragraph(paragraph, text):
    """Reemplaza texto y conserva el formato del primer fragmento del párrafo."""
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(text)


def main():
    if not SOURCE.exists():
        raise FileNotFoundError(f"No se encontró el DOCX de origen: {SOURCE}")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SOURCE, OUTPUT)
    document = Document(OUTPUT)

    replacements = {
        221: (
            "Fase 2: Diseño de Arquitectura y Modelo de Datos: Diseño de una "
            "arquitectura web basada en React y Vite para la interfaz, y Cloud "
            "Firestore como base de datos NoSQL. Se definirán las colecciones "
            "inventario, usuarios, roles y registrosRapidos, así como las "
            "interfaces web (UI/UX) enfocadas en la usabilidad."
        ),
        222: (
            "Fase 3: Desarrollo de Módulos Core: Implementación de los módulos "
            "de control de acceso por roles, inventario, registro de equipos, "
            "ventas, almacén, despachos, reportes y validación de números de "
            "serie. Se integrará el escaneo mediante cámara o códigos QR cuando "
            "el proceso operativo lo requiera."
        ),
        223: (
            "Fase 4: Pruebas del Sistema: Ejecución de pruebas funcionales, de "
            "integración y de aceptación de usuario (UAT) para validar el registro "
            "de inventario, la prevención de seriales duplicados, los despachos, "
            "los permisos y la generación de reportes. Para las pruebas de "
            "desarrollo se empleará Firebase Emulator Suite, evitando afectar los "
            "datos del entorno productivo."
        ),
        224: (
            "Fase 5: Capacitación y Despliegue: Entrenamiento del personal "
            "operativo, carga o migración controlada del inventario inicial y "
            "publicación de la aplicación web en Firebase Hosting. El despliegue "
            "se realizará después de validar las pruebas y las reglas de acceso "
            "del proyecto Firebase de producción."
        ),
        227: (
            "Arquitectura de Software: La propuesta adopta una arquitectura web "
            "cliente-servidor basada en servicios serverless. El frontend se "
            "desarrollará con React y Vite; Cloud Firestore gestionará la "
            "persistencia y sincronización de datos; y Firebase Functions atenderá "
            "procesos automáticos o sensibles, como los informes programados. Como "
            "mejora de mantenibilidad, se plantea separar la presentación, la lógica "
            "de aplicación, el dominio y la infraestructura de Firebase."
        ),
        228: (
            "Base de Datos: Se utilizará Cloud Firestore, una base de datos NoSQL "
            "organizada en colecciones y documentos, no una base relacional MySQL. "
            "Las colecciones principales serán inventario, usuarios, roles y "
            "registrosRapidos. Firestore permitirá la consulta y sincronización en "
            "tiempo real de los movimientos de inventario, ventas y despachos."
        ),
        229: (
            "Seguridad y Protección de Datos: La propuesta contemplará el control "
            "de acceso mediante roles y permisos, Firebase Authentication y reglas "
            "de seguridad de Firestore. Las claves, tokens y parámetros sensibles "
            "se gestionarán con variables de entorno y secretos de Firebase, sin "
            "incluirlos en el código fuente. La validación de seriales únicos se "
            "reforzará en la capa de servidor para reducir duplicidades en operaciones "
            "simultáneas. Las políticas de respaldo deberán definirse y verificarse "
            "en la configuración administrativa del proyecto Firebase."
        ),
        240: (
            "Descripción: Cámara integrada de teléfono o computadora y, de forma "
            "opcional, lector USB o inalámbrico compatible."
        ),
        241: (
            "Explicación corta: El sistema incorpora escaneo mediante cámara con "
            "html5-qrcode para capturar códigos QR o números de serie. Un lector "
            "óptico físico puede incorporarse como periférico complementario para "
            "agilizar el ingreso y salida de equipos."
        ),
        246: (
            "Descripción: React 19, Vite, JavaScript (JSX), HTML5 y CSS3."
        ),
        247: (
            "Explicación corta: React permite construir la interfaz por componentes; "
            "Vite administra el entorno de desarrollo y compilación; JavaScript, JSX, "
            "HTML y CSS permiten implementar la lógica y la presentación de la "
            "aplicación web."
        ),
        249: (
            "Descripción: Firebase Cloud Firestore, Firebase Authentication y "
            "Firebase Functions."
        ),
        250: (
            "Explicación corta: Cloud Firestore almacena el inventario y sincroniza "
            "los cambios en tiempo real; Firebase Authentication gestiona la "
            "identidad de los usuarios; y Firebase Functions ejecuta procesos "
            "automáticos, como informes programados. Para desarrollo se utilizará "
            "Firebase Emulator Suite, aislado del entorno productivo."
        ),
        252: "Descripción: Firebase Hosting.",
        253: (
            "Explicación corta: Servicio de despliegue propuesto para publicar la "
            "aplicación web compilada de forma segura. La versión de desarrollo y "
            "pruebas se mantendrá aislada de producción mediante emuladores o un "
            "proyecto Firebase independiente."
        ),
    }

    for index, text in replacements.items():
        replace_paragraph(document.paragraphs[index], text)

    document.save(OUTPUT)
    print(f"Documento corregido creado: {OUTPUT}")


if __name__ == "__main__":
    main()
