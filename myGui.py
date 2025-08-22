"""
Name: Julian Remson
Date: 9/4/24
Class: IST Period 3
Project: Master Project GUI
"""

#Imports
import tkinter as tk
import webbrowser
from PIL import ImageTk, Image
from myDb import MyDb
from tkinter import messagebox

class MyGui:
    
    #Dummy Methon
    def dummyMethod(self):
        messagebox.showinfo(message = "Function not Intialized")
  
    #DE Website
    def openweb(self):
        new = 1
        try:
            url = "file:///C:/Users/drago/OneDrive/Documents/IST/HTML/Projects/Bootstrap%20Project/index.html"
            webbrowser.open(url, new = new)
        except FileNotFoundError:
            print("File not found")

    #Help
    def userHelp(self):
        messagebox.showinfo(title = "Help", message = """The accepted values for the table are as follows:\n
                            Duck Name: str
                            Duck Color: 0-8
                            Duck Weight: Float
                            Duck Decor: solid or custom
                            Duck Age: int
                            Duck Glitter: 0-1
                            Duck Job: str""")

    #Database connect/disconnect
    def dbBtnConnectDisconnect(self):
        if (self.btnConnectDisconnect.config('relief')[-1] == 'sunken'):
            self.btnConnectDisconnect.config(relief="raised", fg = "red", text = "Connect")
            self.mainDb.dbDisconnect()
            self.clsRecord()
        else:
            self.btnConnectDisconnect.config(relief="sunken", fg = "green", text = "Disconnect")
            self.mainDb.dbConnect()
            self.mainDb.dataLocation = 0
            self.displayRecord()
    
    #Display Records (CRUD: R)
    def displayRecord(self):
        try:
            self.mainDb.displayRecord()
            self.clsRecord()

            self.entryDuckID.insert(tk.END, self.mainDb.duckId)
            self.entryDuckName.insert(tk.END, self.mainDb.duckName)
            self.entryDuckColor.insert(tk.END, self.mainDb.duckColor)
            self.entryDuckWeight.insert(tk.END, self.mainDb.duckWeight)
            self.entryDuckDecor.insert(tk.END, self.mainDb.duckDecor)
            self.entryDuckAge.insert(tk.END, self.mainDb.duckAge)
            self.entryDuckGlitter.insert(tk.END, self.mainDb.duckGlitter)
            self.entryDuckJob.insert(tk.END, self.mainDb.duckJob)

            self.mainDb.recordMinMax()
            self.duckImageColor()
        except IndexError:
            messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")

    #Actively changes image
    def duckImageColor(self):
        match (self.mainDb.duckColor):
            case "red":
                self.imgSelectedColor = self.imgRedDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Flash_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "orange":
                self.imgSelectedColor = self.imgOrangeDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Orange_Glitter_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "yellow":
                self.imgSelectedColor = self.imgYellowDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Yellow_Glitter_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "green":
                self.imgSelectedColor = self.imgGreenDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Green_Glitter_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "blue":
                self.imgSelectedColor = self.imgBlueDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Blue_Glitter_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "purple":
                self.imgSelectedColor = self.imgPurpleDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Purple_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "pink":
                self.imgSelectedColor = self.imgPinkDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Pink_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 300, y = -100)

            case "white":
                self.imgSelectedColor = self.imgWhiteDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\White_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 350, y = 20)

            case "black":
                self.imgSelectedColor = self.imgBlackDuck
                try:
                    self.currentImage = ImageTk.PhotoImage(Image.open('C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Black_Duck.png'))
                except FileNotFoundError:
                    print("File not found")
                self.lblDuck.configure(image = self.currentImage)
                self.lblDuck.place(x = 400, y = 100)

            case _:
                self.lblDuck.place_forget()

    #About Page
    def aboutMe(self):
        messagebox.showinfo(title = "About", message = "This program is a duck endorsed product (Q.U.A.C.K)\n Quality, Unerstading, Actvism, Cotrol, Kan't spell")

    #Navigation for records
    def moveRecord(self, jumpNum):
        if (self.mainDb.dbConnectionStatus):
            try:
                self.mainDb.dataLocation = self.mainDb.dataLocation + jumpNum

                if (self.mainDb.dataLocation >= self.mainDb.recMax):
                    self.mainDb.dataLocation = self.mainDb.recMax - 1

                if (self.mainDb.dataLocation <= 0):
                    self.mainDb.dataLocation = 0

                self.displayRecord()
            except IndexError:
                messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")
        else:
            pass
        
    #Record C.R.U.D
    
    #Delete
    def deleteRecord(self):
        if (self.mainDb.dbConnectionStatus == True):
            try:
                self.deleteMessage = "Are you sure you want to delete record: \n%s\n%s" % (str(self.mainDb.duckId), str(self.mainDb.duckName))
                self.confirmDelete = messagebox.askokcancel(title = "Confirm", message = self.deleteMessage)
                if (self.confirmDelete == True):
                    self.mainDb.dbDelete()
                    self.moveRecord(-1)
                    self.mainDb.dbDisconnect()
                    self.mainDb.dbConnect()
                    self.displayRecord()
                else:
                    pass
            except IndexError:
                messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")
        else:
            pass

    #Create
    def createRecord(self):
        if (self.mainDb.dbConnectionStatus == True):
            try:
                self.mainDb.duckName = self.entryDuckName.get()
                self.mainDb.duckColor = self.entryDuckColor.get()
                self.mainDb.duckWeight = self.entryDuckWeight.get()
                self.mainDb.duckDecor = self.entryDuckDecor.get()
                self.mainDb.duckAge = self.entryDuckAge.get()
                self.mainDb.duckGlitter = self.entryDuckGlitter.get()
                self.mainDb.duckJob = self.entryDuckJob.get()
                self.mainDb.dbCreate()
                self.mainDb.dbDisconnect()
                self.clsRecord()
                self.mainDb.dbConnect()
                self.displayRecord()
                self.mainDb.recordMinMax()
                self.btnSaveRec.place_forget()
            except IndexError:
                messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")
            except:
                messagebox.showinfo(title = "Record Error", message = "Please use acceptable values")
        else:
            pass

    #Update
    def updateRecord(self):
        if (self.mainDb.dbConnectionStatus == True):
            try:
                self.mainDb.duckName = self.entryDuckName.get()
                self.mainDb.duckColor = self.entryDuckColor.get()
                self.mainDb.duckWeight = self.entryDuckWeight.get()
                self.mainDb.duckDecor = self.entryDuckDecor.get()
                self.mainDb.duckAge = self.entryDuckAge.get()
                self.mainDb.duckGlitter = self.entryDuckGlitter.get()
                self.mainDb.duckJob = self.entryDuckJob.get()
                self.mainDb.dbUpdate()
                self.mainDb.dbDisconnect()
                self.clsRecord()
                self.mainDb.dbConnect()
                self.displayRecord()
                self.mainDb.recordMinMax()
                self.displayRecord()
            except IndexError:
                messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")
            except:
                messagebox.showinfo(title = "Record Error", message = "Please use acceptable values")
        else:
            pass

    #Clear Records
    def clsRecord(self):
        if (self.mainDb.dbConnectionStatus == True):
            try:
                self.entryDuckID.delete(0, tk.END)
                self.entryDuckName.delete(0, tk.END)
                self.entryDuckColor.delete(0, tk.END)
                self.entryDuckWeight.delete(0, tk.END)
                self.entryDuckDecor.delete(0, tk.END)
                self.entryDuckAge.delete(0, tk.END)
                self.entryDuckGlitter.delete(0, tk.END)
                self.entryDuckJob.delete(0, tk.END)
            except IndexError:
                messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")
        else:
            pass

    #Separate cls for Create Rec function
    def createCls(self):
        if (self.mainDb.dbConnectionStatus == True):
            try:
                self.entryDuckID.delete(0, tk.END)
                self.entryDuckName.delete(0, tk.END)
                self.entryDuckColor.delete(0, tk.END)
                self.entryDuckWeight.delete(0, tk.END)
                self.entryDuckDecor.delete(0, tk.END)
                self.entryDuckAge.delete(0, tk.END)
                self.entryDuckGlitter.delete(0, tk.END)
                self.entryDuckJob.delete(0, tk.END)
                self.btnSaveRec.place(x = 310, y = 375)
            except IndexError:
                messagebox.showinfo(title = "Connection Error", message = "Please connect to the database first")
        else:
            pass

    #Pulls all records and displays them
    def viewAllRecords(self):
        self.simpData = str(self.mainDb.data)
        self.simpData = self.simpData.replace(")", "\n",)
        self.simpData = self.simpData.replace(", (", "",)
        self.simpData = self.simpData.replace("(", "")
        self.simpData = self.simpData.replace("[", "",)
        self.simpData = self.simpData.replace("]", "",)
        messagebox.showinfo(title = "All Records", message = self.simpData)

    #Contact Page
    def contactPage(self):
        messagebox.showinfo(title = "Contact Us", message = "Email: duckEnterprises@DE.com\nPhone: 570-883-DUCK")

    def __init__(self):

        #Call tkinter's constructer
        self.mainWin = tk.Tk()

        #Instantiating the database class
        self.mainDb = MyDb()
        
        #Program starting window size
        self.mainWin.geometry("800x525")

        #Window Customization
        self.mainWin.configure(bg = "#5c94b8")
        self.mainWin.resizable(False, False)

        #Title of window
        self.mainWin.title(" Ducky Enterprises")

        #Create a main window frame
        self.frame = tk.Frame(self.mainWin, width = 1000, height = 1000)

        #MENU:

        #Creates a menu
        self.menuBar = tk.Menu(self.mainWin)
        self.mainWin['menu'] = self.menuBar

        #Adds a tab called 'File' and adds commands to it (Save, Exit)
        self.fileMenu = tk.Menu(self.menuBar, tearoff = 0)
        self.menuBar.add_cascade(menu = self.fileMenu, label = "File")
        self.fileMenu.add_command(label = "Exit", command = self.mainWin.destroy)
        self.fileMenu.add_command(label = "Save", command = self.mainDb.dbSave)

        #Adds a tab called 'Database' and adds commands to it(Connect/Disconnect, Save, CRUD, View All)
        self.databaseMenu = tk.Menu(self.menuBar, tearoff = 0)
        self.menuBar.add_cascade(menu = self.databaseMenu, label = "Database")
        self.databaseMenu.add_command(label = "Connect/Disconnect", command = self.dbBtnConnectDisconnect)
        self.databaseMenu.add_command(label = "Create", command = self.createCls)
        self.databaseMenu.add_command(label = "Update", command = self.updateRecord)
        self.databaseMenu.add_command(label = "Delete", command = self.deleteRecord)
        self.databaseMenu.add_command(label = "View All", command = self.viewAllRecords)

        #Adds a tab called 'Help' and adds commands to it (Help, About, DE Website, Contact Us)
        self.helpMenu = tk.Menu(self.menuBar, tearoff = 0)
        self.menuBar.add_cascade(menu = self.helpMenu, label = "Help")
        self.helpMenu.add_command(label = "Help", command = self.userHelp)
        self.helpMenu.add_command(label = "About", command = self.aboutMe)
        self.helpMenu.add_command(label = "DE Website", command = self.openweb)
        self.helpMenu.add_command(label = "Contact Us", command = self.contactPage)
        
        #Entry/s for duck
        self.entryDuckID = tk.Entry(self.mainWin, bg = "white", fg = "black", width = 2)
        self.entryDuckName = tk.Entry(self.mainWin, bg = "white", fg = "black")
        self.entryDuckColor = tk.Entry(self.mainWin, bg = "white", fg = "black")
        self.entryDuckWeight = tk.Entry(self.mainWin, bg = "white", fg = "black")
        self.entryDuckDecor = tk.Entry(self.mainWin, bg = "white", fg = "black")
        self.entryDuckAge = tk.Entry(self.mainWin, bg = "white", fg = "black")
        self.entryDuckGlitter = tk.Entry(self.mainWin, bg = "white", fg = "black")
        self.entryDuckJob = tk.Entry(self.mainWin, bg = "white", fg = "black")

        #Duck Image
        self.imgSelectedColor = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Flash_Duck.png'
        self.imgRedDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Flash_Duck.png'
        self.imgOrangeDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Orange_Glitter_Duck.png'
        self.imgYellowDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Yellow_Glitter_Duck.png'
        self.imgGreenDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Green_Glitter_Duck.png'
        self.imgBlueDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Blue_Glitter_Duck.png'
        self.imgPurpleDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Purple_Duck.png'
        self.imgPinkDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Pink_Duck.png'
        self.imgWhiteDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\White_Duck.png'
        self.imgBlackDuck = 'C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\Black_Duck.png'
        try:
            self.imgDuck = Image.open(self.imgSelectedColor)
            self.imgResizedDuck = self.imgDuck.resize((443, 567))
            self.imgRDuck = ImageTk.PhotoImage(self.imgResizedDuck)
            self.lblDuck = tk.Label(self.mainWin, image = self.imgRDuck, bg = "#5c94b8")
        except FileNotFoundError:
            print("File not found")
        

        #Labels for duck
        self.lblDuckName = tk.Label(self.mainWin, text = "Duck Name:", bg = "#5c94b8", fg = "white")
        self.lblDuckColor = tk.Label(self.mainWin, text = "Duck Color:", bg = "#5c94b8", fg = "white")
        self.lblDuckWeight = tk.Label(self.mainWin, text = "Duck Weight:", bg = "#5c94b8", fg = "white")
        self.lblDuckDecor = tk.Label(self.mainWin, text = "Duck Decor:", bg = "#5c94b8", fg = "white")
        self.lblDuckAge = tk.Label(self.mainWin, text = "Duck Age:", bg = "#5c94b8", fg = "white")
        self.lblDuckGlitter = tk.Label(self.mainWin, text = "Duck Glitter:", bg = "#5c94b8", fg = "white")
        self.lblDuckJob = tk.Label(self.mainWin, text = "Duck Job:", bg = "#5c94b8", fg = "white")

        #BUTTONS FOR NAVIGATION:

        #Down
        self.btnFirst = tk.Button(self.mainWin, text = "|<-", height = 1, width = 4, 
                                  bg = "#5c8ab8" , fg = "white", command = lambda: self.moveRecord(-self.mainDb.recMax))
        self.btnBack5 = tk.Button(self.mainWin, text = "<<", height = 1, width = 4, 
                                  bg = "#5c8ab8" , fg = "white", command = lambda: self.moveRecord(-3))
        self.btnBack1 = tk.Button(self.mainWin, text = "<", height = 1, width = 4, 
                                  bg = "#5c8ab8" , fg = "white",command = lambda: self.moveRecord(-1))

        #Up
        self.btnForward1 = tk.Button(self.mainWin, text = ">", height = 1, width = 4, 
                                     bg = "#5c8ab8" , fg = "white", command = lambda: self.moveRecord(1))
        self.btnForward5 = tk.Button(self.mainWin, text = ">>", height = 1, width = 4, 
                                     bg = "#5c8ab8" , fg = "white", command = lambda: self.moveRecord(3))
        self.btnLast = tk.Button(self.mainWin, text = "->|", height = 1, width = 4, 
                                     bg = "#5c8ab8" , fg = "white", command = lambda: self.moveRecord(self.mainDb.recMax))

        #Connect/Disconnect Button
        self.btnConnectDisconnect = tk.Button(self.mainWin, text = "Connect", 
                                              command = self.dbBtnConnectDisconnect, relief = "raised", 
                                              fg = "red", height = 2, width = 10)
     
        #Save Record Button
        self.btnSaveRec = tk.Button(self.mainWin, text = "Save", command = self.createRecord, 
                                         height = 1, width = 9, bg = "#5c8ab8" , fg = "white")
                
        #Create Record Button
        self.btnCreateRecord = tk.Button(self.mainWin, text = "Create New", command = self.createCls, 
                                         height = 1, width = 9, bg = "#5c8ab8" , fg = "white")
        
        #Update Record Button
        self.btnUpdateRecord = tk.Button(self.mainWin, text = "Update", command = self.updateRecord,
                                         height = 1, width = 9, bg = "#5c8ab8" , fg = "white")
        
        #Delete Record Button
        self.btnDeleteRecord = tk.Button(self.mainWin, text = "Delete", command = self.deleteRecord,
                                         height = 1, width = 9, bg = "#5c8ab8" , fg = "white")

        #IMAGES:
        
        #Icon
        try:
            self.imgIconPhoto = ImageTk.PhotoImage(file = "C:\\Users\\drago\\OneDrive\\Desktop\\Duck Pics\\iconDuck.png")
            self.mainWin.iconphoto(False, self.imgIconPhoto)
        except FileNotFoundError:
            print("File not found")

        #UI widgets (x,y):

        #BUTTONS

        #Navigation Buttons
        self.btnFirst.place(x = 70, y = 475)
        self.btnBack5.place(x = 110, y = 475)
        self.btnBack1.place(x = 150, y = 475)
        self.btnForward1.place(x = 190, y = 475)
        self.btnForward5.place(x = 230, y = 475)
        self.btnLast.place(x = 270, y = 475)

        #Connect/Disconnect
        self.btnConnectDisconnect.place(x = 145, y = 420)

        #CRUD
        self.btnDeleteRecord.place(x = 70, y = 375)
        self.btnUpdateRecord.place(x = 150, y = 375)
        self.btnSaveRec.place_forget()
        self.btnCreateRecord.place(x = 230, y = 375)
        
        #ENTRIES
        self.entryDuckName.place(x = 130, y = 20)
        self.entryDuckColor.place(x = 130, y = 60)
        self.entryDuckWeight.place(x = 130, y = 100)
        self.entryDuckDecor.place(x = 130, y = 140)
        self.entryDuckAge.place(x = 130, y = 180)
        self.entryDuckGlitter.place(x = 130, y = 220)
        self.entryDuckJob.place(x = 130, y = 260)
        self.entryDuckID.place(x = 180, y = 300)

        #LABELS
        self.lblDuckName.place(x = 40, y = 20)
        self.lblDuckColor.place(x = 40, y = 60)
        self.lblDuckWeight.place(x = 40, y = 100)
        self.lblDuckDecor.place(x = 40, y = 140)
        self.lblDuckAge.place(x = 40, y = 180)
        self.lblDuckGlitter.place(x = 40, y = 220)
        self.lblDuckJob.place(x = 40, y = 260)

        #Launching the UI
        self.mainWin.mainloop()