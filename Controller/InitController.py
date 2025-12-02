"""-----------------------------------------------------------------------------------------------------------------------------------
InitController.py
-----------------------------------------------------------------------------------------------------------------------------------"""


class InitController:
    def __init__(self, navigationController, initView, settings):
        self.navigationController = navigationController
        self.view = initView
        self.settings = settings
        self.view.setController(self)

    def onStartButtonClicked(self):
        name = self.view.getUserName()

        if name == "":
            name = "default"

        self.view.close()
        self.navigationController.showMenuWindow()
        self.settings.setUserName(name)

    def showInitWindow(self):
        self.view.show()
