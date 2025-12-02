"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsStatsView.py
-----------------------------------------------------------------------------------------------------------------------------------"""

from PyQt6 import QtCore, QtGui, QtWidgets


class ResultsStatsView(object):
    def __init__(self, windowTitle):
        self.windowTitle = str(windowTitle)

    def __str__(self):
        return self.windowTitle

    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.setWindowModality(QtCore.Qt.WindowModality.NonModal)
        Form.setEnabled(True)
        Form.resize(1512, 869)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Form.sizePolicy().hasHeightForWidth())
        Form.setSizePolicy(sizePolicy)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(
            "../../Library/CloudStorage/OneDrive-LaSalle/3r CURS/R&D - LA SALLE/Python App/Media/presentation.jpeg"),
                       QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        Form.setWindowIcon(icon)
        Form.setStyleSheet("background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                           "                             stop: 0 #E6F7FF, stop: 0.4 #C2E2FF,\n"
                           "                             stop: 0.5 #A0D2FF, stop: 1.0 #FFFFFF);")
        Form.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(Form)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.exitButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.exitButton.sizePolicy().hasHeightForWidth())
        self.exitButton.setSizePolicy(sizePolicy)
        self.exitButton.setMinimumSize(QtCore.QSize(50, 50))
        self.exitButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.exitButton.setStyleSheet("QPushButton:focus {\n"
                                      "    border: 1px solid black;\n"
                                      "}\n"
                                      "\n"
                                      "QToolTip {\n"
                                      "    background-color: white;\n"
                                      "}")
        self.exitButton.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.exitButton.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("View/Views/Media/exit.png"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.exitButton.setIcon(icon1)
        self.exitButton.setIconSize(QtCore.QSize(50, 50))
        self.exitButton.setAutoDefault(False)
        self.exitButton.setDefault(False)
        self.exitButton.setFlat(True)
        self.exitButton.setObjectName("exitButton")
        self.gridLayout.addWidget(self.exitButton, 0, 1, 1, 1)
        spacerItem = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                           QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem, 3, 0, 1, 2)
        spacerItem1 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        self.gridLayout.addItem(spacerItem1, 5, 0, 1, 2)
        self.title = QtWidgets.QLabel(parent=Form)
        self.title.setStyleSheet("font-size:36pt; font-weight:700; color: #0096FF; background: none")
        self.title.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.title.setObjectName("title")
        self.gridLayout.addWidget(self.title, 2, 0, 1, 2)
        spacerItem2 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Preferred)
        self.gridLayout.addItem(spacerItem2, 1, 0, 1, 2)
        self.table = QtWidgets.QTableWidget(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.table.sizePolicy().hasHeightForWidth())
        self.table.setSizePolicy(sizePolicy)
        self.table.setMinimumSize(QtCore.QSize(0, 0))
        self.table.setMaximumSize(QtCore.QSize(1464, 16777215))
        font = QtGui.QFont()
        font.setFamily("Helvetica Neue")
        font.setPointSize(12)
        self.table.setFont(font)
        self.table.setLayoutDirection(QtCore.Qt.LayoutDirection.LeftToRight)
        self.table.setAutoFillBackground(False)
        self.table.setStyleSheet("QTableWidget {\n"
                                 "    alternate-background-color: #C2E2FF;\n"
                                 "    background-color: white;\n"
                                 "    color: black;\n"
                                 "    border: none;\n"
                                 "}\n"
                                 "\n"
                                 "QHeaderView::section:horizontal {\n"
                                 "    background-color: #0096FF;\n"
                                 "    color: white;\n"
                                 "    height: 30px; \n"
                                 "    font-family: \"Helvetica Neue\", \"San Francisco\", sans-serif; \n"
                                 "    font-weight: bold;\n"
                                 "    font-size: 14px;\n"
                                 "    border: none;\n"
                                 "}\n"
                                 "\n"
                                 "QHeaderView::section:vertical {\n"
                                 "    background-color: #0096FF;\n"
                                 "    color: white;\n"
                                 "    height: 30px; \n"
                                 "    font-family: \"Helvetica Neue\", \"San Francisco\", sans-serif;\n"
                                 "     font-weight: bold;\n"
                                 "    font-size: 14px;\n"
                                 "    border: none;\n"
                                 "}\n"
                                 "\n"
                                 "QTableWidget::item {\n"
                                 "    font-family: \"Helvetica Neue\", \"San Francisco\", sans-serif;\n"
                                 "    font-weight: bold;\n"
                                 "    font-size: 14px;\n"
                                 "    text-align: center; \n"
                                 "}\n"
                                 "\n"
                                 "QTableWidget::item:selected {\n"
                                 "    background-color:  #0096FF;\n"
                                 "    color: white;\n"
                                 "    font-family: \"Helvetica Neue\", \"San Francisco\", sans-serif;\n"
                                 "    font-weight: bold;\n"
                                 "}")
        self.table.setSizeAdjustPolicy(QtWidgets.QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setProperty("showDropIndicator", True)
        self.table.setDragDropOverwriteMode(False)
        self.table.setAlternatingRowColors(True)
        self.table.setTextElideMode(QtCore.Qt.TextElideMode.ElideMiddle)
        self.table.setVerticalScrollMode(QtWidgets.QAbstractItemView.ScrollMode.ScrollPerItem)
        self.table.setHorizontalScrollMode(QtWidgets.QAbstractItemView.ScrollMode.ScrollPerItem)
        self.table.setShowGrid(True)
        self.table.setGridStyle(QtCore.Qt.PenStyle.NoPen)
        self.table.setWordWrap(True)
        self.table.setCornerButtonEnabled(True)
        self.table.setObjectName("table")
        self.table.setColumnCount(9)
        self.table.setRowCount(13)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(4, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(5, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(6, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(7, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setHorizontalHeaderItem(8, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        font = QtGui.QFont()
        font.setPointSize(14)
        item.setFont(font)
        self.table.setItem(1, 1, item)
        item = QtWidgets.QTableWidgetItem()
        self.table.setItem(3, 3, item)
        self.table.horizontalHeader().setVisible(True)
        self.table.horizontalHeader().setCascadingSectionResizes(False)
        self.table.horizontalHeader().setDefaultSectionSize(160)
        self.table.horizontalHeader().setHighlightSections(False)
        self.table.horizontalHeader().setMinimumSectionSize(20)
        self.table.horizontalHeader().setSortIndicatorShown(False)
        self.table.horizontalHeader().setStretchLastSection(False)
        self.table.verticalHeader().setVisible(True)
        self.table.verticalHeader().setCascadingSectionResizes(False)
        self.table.verticalHeader().setDefaultSectionSize(30)
        self.table.verticalHeader().setHighlightSections(False)
        self.table.verticalHeader().setMinimumSectionSize(10)
        self.table.verticalHeader().setSortIndicatorShown(False)
        self.table.verticalHeader().setStretchLastSection(False)

        # FIXME: Changed this
        self.table.verticalHeader().setFixedWidth(24)  # Set the width of the vertical header to 50 pixels
        self.table.verticalHeader().setDefaultAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.table, 4, 0, 1, 2)
        self.horizontalLayout_2.addLayout(self.gridLayout)

        self._retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def _retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", self.windowTitle))
        self.exitButton.setToolTip(_translate("Form", "Exit"))
        self.title.setText(_translate("Form", self.windowTitle))
        self.table.setSortingEnabled(False)
        item = self.table.horizontalHeaderItem(0)
        item.setText(_translate("Form", "Attempt ID"))
        item = self.table.horizontalHeaderItem(1)
        item.setText(_translate("Form", "User name"))
        item = self.table.horizontalHeaderItem(2)
        item.setText(_translate("Form", "Rounds No."))
        item = self.table.horizontalHeaderItem(3)
        item.setText(_translate("Form", "Points No."))
        item = self.table.horizontalHeaderItem(4)
        item.setText(_translate("Form", "Samples/point No."))
        item = self.table.horizontalHeaderItem(5)
        item.setText(_translate("Form", "Distance (cm)"))
        item = self.table.horizontalHeaderItem(6)
        item.setText(_translate("Form", "Screen"))
        item = self.table.horizontalHeaderItem(7)
        item.setText(_translate("Form", "Camera"))
        item = self.table.horizontalHeaderItem(8)
        item.setText(_translate("Form", "Prediction method"))
        __sortingEnabled = self.table.isSortingEnabled()
        self.table.setSortingEnabled(False)
        self.table.setSortingEnabled(__sortingEnabled)
