import asyncio
import sys

import PySide6.QtAsyncio as QtAsyncio
from PySide6.QtWidgets import QApplication

from constants import APPLICATION_NAME
from db.create_db import create_db


# from ui.main_window import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # TODO: Check if display name is set only using setApplicationName()
    QApplication.setApplicationName(APPLICATION_NAME)
    QApplication.setOrganizationName(APPLICATION_NAME)
    QApplication.setApplicationName(APPLICATION_NAME)

    QtAsyncio.run(create_db(), handle_sigint=True, keep_running=False)

    # QAsyncio: https://doc.qt.io/qtforpython-6/PySide6/QtAsyncio/index.html
    # window = MainWindow()
    # window.show()

    # app.aboutToQuit.connect(window.close_app)
