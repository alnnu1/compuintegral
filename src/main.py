import asyncio
import sys

from PySide6.QtCore import QLibraryInfo, QLocale, QTranslator
from PySide6.QtWidgets import QApplication
from qasync import QEventLoop

from constants import APPLICATION_NAME
from db.create_db import create_db
from resources import rc_linguist  # noqa: F401
from ui.dialogs import LoginDialog
from ui.main_window import MainWindow


async def main(app):
    app_close_event = asyncio.Event()
    app.aboutToQuit.connect(app_close_event.set)

    await create_db()

    def on_login_accepted():
        main_window = MainWindow(login_dialog.empleado)
        main_window.show()

    login_dialog = LoginDialog()
    login_dialog.accepted.connect(on_login_accepted)
    login_dialog.show()

    await app_close_event.wait()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    path = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
    translator = QTranslator(app)
    if translator.load(QLocale.system(), "qtbase", "_", path):
        app.installTranslator(translator)
    translator = QTranslator(app)
    path = ":/translations"
    if translator.load(QLocale.system(), "compuintegral", "_", path):
        app.installTranslator(translator)

    QApplication.setApplicationName(APPLICATION_NAME)
    QApplication.setOrganizationName(APPLICATION_NAME)

    asyncio.run(main(app), loop_factory=QEventLoop)
