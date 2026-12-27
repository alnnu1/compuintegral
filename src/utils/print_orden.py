from jinja2 import Template
from PySide6.QtCore import QFile, QIODevice
from PySide6.QtGui import QPagedPaintDevice, QPageSize, QTextDocument
from PySide6.QtPrintSupport import QPrintDialog, QPrinter

from db.models import Orden
from resources import rc_templates  # noqa: F401


# Consider using docx instead of HTML if is more convinent
async def print_orden(self, orden: Orden):
    """
    Remplaza los valores de la plantilla de servicio de Ordenes, inmediatamente
    solicita al usuario final para imprimirlo
    """

    if True:
        template_path = ":/templates/plantilla_orden.html"

        file = QFile(template_path)
        if not file.open(QIODevice.OpenModeFlag.ReadOnly | QIODevice.OpenModeFlag.Text):
            raise FileNotFoundError("Template not found")

        template_content = bytes(file.readAll()).decode("utf-8")
        file.close()

    template = Template(template_content, enable_async=True)

    output = await template.render_async(
        orden_id=orden.orden_id,
        orden_problema=orden.problema,
        orden_fecha=orden.fecha_ingreso,
        equipo_nombre=orden.equipo.nombre_equipo,
        equipo_descripcion=orden.equipo.descripcion,
        cliente_nombre=orden.equipo.propietario.nombre,
        cliente_telefono=orden.equipo.propietario.telefono_format,
        responsable=orden.responsable.nombre_publico,
    )

    # Printing takes too much time mainly because of printer discovery, from what i saw
    # initializing both QPrinter and QPrintDialog both takes a certain amount of time to
    # finish from searching, find if is possible to lower the amount of time it takes to
    # do discovery in the network, a solution would be to initialize both instances on
    # startup, and use the instances here instead, however seems that it only happens on linux
    printer = QPrinter(QPrinter.PrinterMode.ScreenResolution)
    printer.setPdfVersion(QPagedPaintDevice.PdfVersion.PdfVersion_1_6)
    printer.setPageSize(QPageSize.PageSizeId.Letter)

    document = QTextDocument()
    document.setHtml(output)

    print_dialog = QPrintDialog(printer, self)
    if print_dialog.exec() == QPrintDialog.DialogCode.Accepted:
        document.print_(printer)
