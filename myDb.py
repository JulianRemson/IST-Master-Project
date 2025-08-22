"""
Name: Julian Remson
Date: 28/3/24
Class: IST Period 3
Project: Master Project Database
"""

# Imports
import mysql.connector

class MyDb:

    data = []
    size = []
    dataLocation = 1
    recMax = 0
    dbConnectionStatus = False

    # Function to connect to the database
    def dbConnect(self):  
        try:
            self.myDb = mysql.connector.connect(
                host = "localhost",
                user = "root",
                password = "",
                database = ""
            )
        except ConnectionError as error:
            print("Connect Error: " + str(error))
  
        self.myCursor = self.myDb.cursor(buffered = True)
        self.myCursor.execute("SELECT * FROM duckStats")
        self.data = self.myCursor.fetchall()
        self.dbConnectionStatus = True

    # Function to disconnect to the database
    def dbDisconnect(self):
        self.myCursor.close()
        self.myDb.close()
        self.dbConnectionStatus = False

    # Function to catch the table's values
    def displayRecord(self):
        (self.duckId, self.duckName, self.duckColor, self.duckWeight, 
        self.duckDecor, self.duckAge, self.duckGlitter, self.duckJob) = (self.data[self.dataLocation])
        if (self.duckGlitter != 0 or self.duckGlitter == True):
            self.duckGlitter = 1
        else:
            self.duckGlitter = 0

    # Function that obtains the min/max of the table
    def recordMinMax(self):
        self.myCursor.execute("SELECT Id FROM duckStats")
        self.size = self.myCursor.fetchall()
        self.recMax = len(self.size)

    # Function to create new values for the table
    def dbCreate(self):
        if (self.dbConnectionStatus == True):
            self.myCursor.execute("INSERT INTO duckStats (duckName, duckColor, duckWeight, duckDecor, duckAge, duckGlitter, duckJob) VALUES ('%s', '%s', '%s', '%s', '%s', '%s', '%s')" 
                                % (self.duckName, self.duckColor, self.duckWeight, self.duckDecor, self.duckAge, self.duckGlitter, self.duckJob))
            self.myDb.commit()
        else:
            pass

    # Function that updates the current values of the table
    def dbUpdate(self):
        if (self.dbConnectionStatus == True):
            self.myCursor.execute(("UPDATE duckStats SET duckName = '%s', duckColor = '%s', duckWeight = '%s', duckDecor = '%s', duckAge = '%s', duckGlitter = '%s', duckJob = '%s' WHERE Id = ('%s')")
                                % (self.duckName, self.duckColor, self.duckWeight, self.duckDecor, self.duckAge, self.duckGlitter, self.duckJob, self.duckId))
            self.myDb.commit()
        else:
            pass

    # Function that deletes the current values of the table
    def dbDelete(self):
        if (self.dbConnectionStatus == True):
            try:
                self.myCursor.execute("DELETE FROM duckStats WHERE Id = '%s'" % (str(self.duckId)))
                self.myDb.commit()
            except ValueError as error:
                print("Delete Error: %s", error)
        else:
            pass

    # Function that saves the current changes
    def dbSave(self):
        if (self.dbConnectionStatus == True):
            self.myDb.commit()
        else:
            return
