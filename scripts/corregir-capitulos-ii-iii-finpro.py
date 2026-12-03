"""Genera la versión II de la tesis con correcciones en Capítulos II, III y IV.

No modifica el DOCX anterior ni el archivo fuente del usuario.
"""

from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".docx-tools"))

from docx import Document

SOURCE = ROOT / "docs" / "PROYECTO-INNOVACION-MEJORA-FINPRO-REVISION-TECNICA.docx"
OUTPUT = ROOT / "docs" / "PROYECTO-INNOVACION-MEJORA-FINPRO-REVISION-TECNICA-V2.docx"


def replace_paragraph(paragraph, text):
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(text)


def main():
    if not SOURCE.exists():
        raise FileNotFoundError(f"No se encontró el DOCX de origen: {SOURCE}")

    shutil.copy2(SOURCE, OUTPUT)
    document = Document(OUTPUT)

    replacements = {
        123: (
            "Optimizar el control de inventario y fortalecer la trazabilidad de las "
            "entradas, ventas y despachos en el área de almacén mediante la "
            "implementación propuesta de un sistema web denominado FINPRO Store."
        ),
        125: (
            "Analizar y documentar los requerimientos funcionales y no funcionales "
            "de los procesos actuales de registro de equipos, inventario, ventas y "
            "despachos."
        ),
        126: (
            "Diseñar la arquitectura web, el modelo de datos NoSQL en Cloud "
            "Firestore y la interfaz gráfica del sistema para asegurar una interacción "
            "clara y fácil de usar para el personal autorizado."
        ),
        127: (
            "Desarrollar e integrar los módulos de registro de laptops, inventario, "
            "ventas, almacén, despachos, informes, gestión de usuarios y validación "
            "de números de serie."
        ),
        128: (
            "Realizar pruebas funcionales, de integración y de aceptación de usuario "
            "en un entorno de pruebas aislado, y preparar el despliegue controlado "
            "del sistema en el entorno productivo de la empresa."
        ),
        152: (
            "Actualmente, el control de inventario de la empresa presenta "
            "oportunidades de mejora en el registro y seguimiento de entradas, "
            "ventas y salidas. Por ello, se propone implementar el sistema web "
            "FINPRO Store para centralizar la información del inventario, reducir la "
            "dependencia de registros manuales y facilitar la consulta de los "
            "movimientos de cada laptop. Se espera obtener beneficios operativos en "
            "el orden de los registros, la trazabilidad de seriales, la preparación "
            "de despachos y la generación de reportes."
        ),
        157: (
            "Teoría de la Gestión de Inventarios: Conjunto de principios y prácticas "
            "orientados a registrar, supervisar y controlar las existencias de una "
            "empresa. Esta teoría sustenta la necesidad de registrar las entradas, "
            "ventas y salidas de laptops para disponer de información oportuna sobre "
            "el stock y sus movimientos."
        ),
        158: (
            "Sistemas de Información y Transformación Digital: Un sistema de "
            "información recopila, procesa, almacena y presenta datos para apoyar "
            "las operaciones y la toma de decisiones. En este proyecto, la "
            "digitalización busca reemplazar registros manuales dispersos por una "
            "plataforma centralizada que permita consultar equipos, seriales, ventas "
            "y despachos."
        ),
        159: (
            "Arquitectura de Aplicaciones Web y Computación en la Nube: La propuesta "
            "se basa en una aplicación web desarrollada con React y Vite. React "
            "permite construir la interfaz mediante componentes reutilizables y Vite "
            "proporciona el entorno de desarrollo y compilación. Cloud Firestore "
            "almacena los datos en colecciones y documentos y permite sincronizar "
            "cambios en tiempo real. La protección de datos se complementará con "
            "Firebase Authentication, reglas de Firestore y permisos por rol."
        ),
        162: (
            "Sistema Web: Aplicación informática accesible mediante un navegador y "
            "protocolos HTTP/HTTPS. En FINPRO Store, el personal autorizado utiliza "
            "la interfaz web para registrar y consultar información de inventario, "
            "ventas, despachos, usuarios e informes."
        ),
        163: (
            "Control de Inventarios: Conjunto de procedimientos y herramientas "
            "tecnológicas destinados a registrar, supervisar y administrar las "
            "entradas, existencias y salidas de laptops. Su finalidad es mejorar la "
            "trazabilidad de los equipos y reducir discrepancias entre el inventario "
            "físico y el registro digital."
        ),
        164: (
            "Base de Datos: Estructura de almacenamiento digital que conserva de "
            "forma persistente la información operacional. En FINPRO Store se "
            "propone Cloud Firestore, una base NoSQL organizada en colecciones y "
            "documentos para almacenar inventario, usuarios, roles y registros "
            "operativos."
        ),
        188: (
            "Efecto en los Materiales e Inventario: Cuando el registro se realiza "
            "de manera manual o dispersa, pueden presentarse diferencias entre el "
            "stock físico y el stock registrado. Esto dificulta conocer con certeza "
            "la disponibilidad y ubicación de los equipos."
        ),
        189: (
            "Efecto en los Tiempos: La búsqueda manual de equipos o la revisión de "
            "cuadernos y archivos puede incrementar el tiempo necesario para "
            "confirmar la disponibilidad, preparar pedidos y registrar despachos."
        ),
        190: (
            "Efecto en los Costos: La información incompleta o desactualizada puede "
            "ocasionar decisiones de compra poco oportunas, reprocesos operativos y "
            "mayor tiempo dedicado a conciliaciones de inventario. El impacto "
            "económico deberá cuantificarse con registros de la empresa."
        ),
        191: (
            "Efecto en los Clientes: Las demoras para verificar equipos disponibles "
            "o preparar un despacho pueden afectar el tiempo de respuesta y el "
            "cumplimiento de los plazos ofrecidos al cliente."
        ),
        192: (
            "Efecto en la Calidad del Servicio: La dependencia de registros manuales "
            "incrementa el riesgo de errores en la selección de un equipo o en sus "
            "especificaciones. La validación de seriales y el registro de despachos "
            "buscan reducir este riesgo; su efecto deberá verificarse mediante pruebas "
            "y mediciones posteriores."
        ),
        209: (
            "Para determinar las causas principales se aplicó un análisis de Pareto "
            "basado en el principio 80/20. La tabla de frecuencias presenta 180 "
            "incidencias registradas durante tres meses como diagnóstico preliminar "
            "del área de almacén. Estos datos deben estar respaldados por registros, "
            "fichas de observación o validación del personal responsable e incluirse "
            "como evidencia en los anexos del proyecto."
        ),
        213: (
            "Conclusión del Análisis de Pareto: Según la tabla y el diagrama, el uso "
            "de registros manuales y la ausencia de un sistema web concentran el 80 % "
            "de las incidencias del diagnóstico preliminar. Por ello, FINPRO Store se "
            "orienta a atender estas causas mediante el registro centralizado de "
            "inventario, ventas y despachos. La reducción real de errores e "
            "ineficiencias deberá medirse y validarse después de la implementación."
        ),
    }

    for index, text in replacements.items():
        replace_paragraph(document.paragraphs[index], text)

    document.save(OUTPUT)
    print(f"Documento corregido creado: {OUTPUT}")


if __name__ == "__main__":
    main()
