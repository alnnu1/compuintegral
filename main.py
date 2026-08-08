import asyncio

from PySide6.QtCore import QLocale, QTranslator
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
)
from qasync import QEventLoop, asyncWrap

from constants import APPLICATION_NAME
from db.create_db import create_db
from db.session_manager import session_manager
from resources import rc_translations  # noqa: F401
from ui.dialogs import LoginDialog
from ui.main_window import MainWindow

if __name__ == "__main__":
    app = QApplication()

    translator = QTranslator(app)
    path = ":/translations"
    if translator.load(QLocale(), "compufacil", "_", path):
        app.installTranslator(translator)

    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationName(APPLICATION_NAME)
    QApplication.setOrganizationName(APPLICATION_NAME)
    QApplication.setApplicationName(APPLICATION_NAME)

    # QAsyncio: https://doc.qt.io/qtforpython-6/PySide6/QtAsyncio/index.html
    # QAsyncio seems to not implement connections to external services based on this
    # `NotImplementedError: QAsyncioEventLoop.create_connection() is not implemented
    event_loop = QEventLoop(app)
    asyncio.set_event_loop(event_loop)

    login_dialog = LoginDialog()

    async def open_login_dialog():
        await create_db()
        # Return authentication result for Empleados
        return await asyncWrap(lambda: login_dialog.exec())

    result = event_loop.run_until_complete(open_login_dialog())

    if result == QDialog.DialogCode.Accepted:
        # Try to check if this fixes the Exception on Windows
        app.aboutToQuit.connect(session_manager.close)
        main_window = MainWindow(login_dialog.empleado)
        main_window.show()

        with event_loop:
            event_loop.run_forever()
    elif result == QDialog.DialogCode.Rejected:
        event_loop.close()
