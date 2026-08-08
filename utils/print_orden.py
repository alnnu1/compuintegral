from os.path import abspath, split

from jinja2 import Environment, FileSystemLoader
from PySide6.QtGui import QPagedPaintDevice, QPageSize, QTextDocument
from PySide6.QtPrintSupport import QPrintDialog, QPrinter

from db.models import Orden


# Consider using docx instead of HTML if is more convinent
async def print_orden(self, orden: Orden, template_path: str | None = None):
    """
    Remplaza los valores de la plantilla de servicio de Ordenes, inmediatamente
    solicita al usuario final para imprimirlo
    """

    if not template_path:
        # TODO: Use a Qt Resource to store the default template, also make a
        # configuration option for the path
        template_path = abspath("./templates/plantilla_orden.html")

    # For some reason we need to seperate the dir and the filename for jinja2
    template_dir, template_filename = split(template_path)

    env = Environment(enable_async=True, loader=FileSystemLoader(template_dir))
    template = env.get_template(template_filename)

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
    # startup, and use the instances here instead
    printer = QPrinter(QPrinter.PrinterMode.ScreenResolution)
    printer.setPdfVersion(QPagedPaintDevice.PdfVersion.PdfVersion_1_6)
    printer.setPageSize(QPageSize.PageSizeId.Letter)

    document = QTextDocument()
    document.setHtml(output)

    print_dialog = QPrintDialog(printer, self)
    if print_dialog.exec() == QPrintDialog.DialogCode.Accepted:
        document.print_(printer)
