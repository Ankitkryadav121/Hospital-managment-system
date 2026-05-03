from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import random
import datetime
import time
import mysql.connector

class Hospital:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1350x700+0+0")

        self.nameoftablet = StringVar()
        self.ref = StringVar()
        self.dose = StringVar()
        self.nooftablet = StringVar()
        self.lot = StringVar()
        self.issuedate = StringVar()
        self.expdate = StringVar()
        self.doseperday = StringVar()
        self.sideeffect = StringVar()
        self.furtherinfo = StringVar()
        self.bloodpressure = StringVar()
        self.patientid = StringVar()
        self.nhsnumber = StringVar()
        self.storageadvice = StringVar()
        self.medication = StringVar()
        self.patientname = StringVar()


   


        lbltitle = Label(self.root, text="Hospital Management System", bd=10, relief=GROOVE, font=("times new roman", 40, "bold"), bg="yellow", fg="red")
        lbltitle.pack(side=TOP, fill=X)

        #=================dataframe===========================
        Dataframe = Frame(self.root, bd=20, relief=RIDGE)
        Dataframe.place(x=0, y=100, width=1280, height=350)

        DataframeLeft = LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=20, font=("times new roman", 12, "bold"), text="Patient Information")
        DataframeLeft.place(x=0, y=5, width=800, height=312)

        DataframeRight = LabelFrame(Dataframe, bd=10, relief=RIDGE, padx=20, font=("times new roman", 12, "bold"), text="Prescription")
        DataframeRight.place(x=810, y=5, width=440, height=312)

        #=================buttonframe===========================
        Buttonframe = Frame(self.root, bd=20, relief=RIDGE)
        Buttonframe.place(x=0, y=455, width=1280, height=70)

        detailsframe = Frame(self.root, bd=20, relief=RIDGE)
        detailsframe.place(x=0, y=535, width=1280, height=120)

        #===============DataframeLeft===========================

        lblName = Label(DataframeLeft, text="Name of tablet", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblName.grid(row=0, column=0)

        comNametablet = ttk.Combobox(DataframeLeft,textvariable=self.nameoftablet, font=("times new roman", 12, "bold"), width=27)
        comNametablet.grid(row=0, column=1)

        comNametablet["value"] = ("Carona", "Paracetamol", "Ibuprofen", "Amoxicillin", "Metformin", "Aspirin")
        comNametablet.current(0)
        comNametablet.grid(row=0, column=1)

        lblreference = Label(DataframeLeft, text="Reference No.", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblreference.grid(row=1, column=0,sticky=W)

        txtreference = Entry(DataframeLeft, textvariable=self.ref, font=("times new roman", 12, "bold"), width=27)
        txtreference.grid(row=1, column=1)

        lbldose = Label(DataframeLeft, text="Dose", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbldose.grid(row=2, column=0,sticky=W)

        txtdose = Entry(DataframeLeft,textvariable=self.dose, font=("times new roman", 12, "bold"), width=27)
        txtdose.grid(row=2, column=1)

        lblnoftablet = Label(DataframeLeft, text="No of tablet", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblnoftablet.grid(row=3, column=0,sticky=W)

        txtnoftablet = Entry(DataframeLeft, textvariable=self.nooftablet, font=("times new roman", 12, "bold"), width=27)
        txtnoftablet.grid(row=3, column=1)

        lbllot= Label(DataframeLeft, text="Lot", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbllot.grid(row=4, column=0,sticky=W)

        txtlot = Entry(DataframeLeft, textvariable=self.lot, font=("times new roman", 12, "bold"), width=27)
        txtlot.grid(row=4, column=1)

        lblissueDa = Label(DataframeLeft, text="Issue Date", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblissueDa.grid(row=5, column=0,sticky=W)

        txtissueDa = Entry(DataframeLeft, textvariable=self.issuedate, font=("times new roman", 12, "bold"), width=27)
        txtissueDa.grid(row=5, column=1)

        lblexpDate = Label(DataframeLeft, text="Exp Date", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblexpDate.grid(row=6, column=0,sticky=W)

        txtexpDate = Entry(DataframeLeft, textvariable=self.expdate, font=("times new roman", 12, "bold"), width=27)
        txtexpDate.grid(row=6, column=1)

        lbldosePerDay = Label(DataframeLeft, text="Dose per day", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbldosePerDay.grid(row=7, column=0,sticky=W)

        txtdosePerDay = Entry(DataframeLeft, textvariable=self.doseperday, font=("times new roman", 12, "bold"), width=27)
        txtdosePerDay.grid(row=7, column=1)

        lblsideEffect = Label(DataframeLeft, text="Side Effect", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblsideEffect.grid(row=0, column=2,sticky=W)

        txtsideEffect = Entry(DataframeLeft, textvariable=self.sideeffect, font=("times new roman", 12, "bold"), width=27)
        txtsideEffect.grid(row=0, column=3)

        lblfurtherInfo = Label(DataframeLeft, text="Further Information", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblfurtherInfo.grid(row=1, column=2,sticky=W)

        txtfurtherInfo = Entry(DataframeLeft, textvariable=self.furtherinfo, font=("times new roman", 12, "bold"), width=27)
        txtfurtherInfo.grid(row=1, column=3)

        lblbloodPressure = Label(DataframeLeft, text="Blood Pressure", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblbloodPressure.grid(row=2, column=2,sticky=W)

        txtbloodPressure = Entry(DataframeLeft, textvariable=self.bloodpressure, font=("times new roman", 12, "bold"), width=27)
        txtbloodPressure.grid(row=2, column=3)

        lblpatientiD = Label(DataframeLeft, text="Patient ID", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblpatientiD.grid(row=3, column=2,sticky=W)

        txtpatientiD = Entry(DataframeLeft, textvariable=self.patientid, font=("times new roman", 12, "bold"), width=27)
        txtpatientiD.grid(row=3, column=3)

        lblnhsNumber = Label(DataframeLeft, text="NHS Number", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblnhsNumber.grid(row=4, column=2,sticky=W)

        txtnhsNumber = Entry(DataframeLeft, textvariable=self.nhsnumber, font=("times new roman", 12, "bold"), width=27)
        txtnhsNumber.grid(row=4, column=3)

        lblstorageAdvice = Label(DataframeLeft, text="Storage Advice", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblstorageAdvice.grid(row=5, column=2,sticky=W)

        txtstorageAdvice = Entry(DataframeLeft, textvariable=self.storageadvice, font=("times new roman", 12, "bold"), width=27)
        txtstorageAdvice.grid(row=5, column=3)

        lblmedication = Label(DataframeLeft, text="Medication", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblmedication.grid(row=6, column=2,sticky=W)

        txtmedication = Entry(DataframeLeft, textvariable=self.medication, font=("times new roman", 12, "bold"), width=27)
        txtmedication.grid(row=6, column=3)

        lblpatientname = Label(DataframeLeft, text="Patient Name", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lblpatientname.grid(row=7, column=2,sticky=W)

        txtpatientname = Entry(DataframeLeft, textvariable=self.patientname, font=("times new roman", 12, "bold"), width=27)
        txtpatientname.grid(row=7, column=3)

        #=================DataframeRight===========================

        self.txtPrescription = Text(DataframeRight, font=("times new roman", 12, "bold"), width=48, height=13, padx=2, pady=6)
        self.txtPrescription.grid(row=0, column=0)


        #=================buttonframe===========================

        btnprescription = Button(Buttonframe,command=self.iPrescriptionData, text="Prescription", font=("times new roman", 12, "bold"), width=22, bg="blue", fg="white")
        btnprescription.grid(row=0, column=0)

        btnprescriptionData = Button(Buttonframe, text="Prescription Data", font=("times new roman", 12, "bold"), width=22, bg="blue", fg="white", command=self.save_prescription_data)
        btnprescriptionData.grid(row=0, column=1)

        btnupdate = Button(Buttonframe,command=self.update_data, text="Update", font=("times new roman", 12, "bold"), width=22, bg="blue", fg="white")
        btnupdate.grid(row=0, column=2)

        btndelete = Button(Buttonframe, text="Delete", font=("times new roman", 12, "bold"), width=22, bg="blue", fg="white", command=self.delete_data)
        btndelete.grid(row=0, column=3)

        btnclear = Button(Buttonframe, text="Clear", font=("times new roman", 12, "bold"), width=22, bg="blue", fg="white", command=self.clear_data)
        btnclear.grid(row=0, column=4)

        btnexit = Button(Buttonframe,command=self.iexit, text="Exit", font=("times new roman", 12, "bold"), width=22, bg="blue", fg="white")
        btnexit.grid(row=0, column=5)

        #=================Table===========================
        #==================scrollbar===========================

        Scrollbar_x = ttk.Scrollbar(detailsframe, orient=HORIZONTAL)
        Scrollbar_y = ttk.Scrollbar(detailsframe, orient=VERTICAL)

        self.hospital_table = ttk.Treeview(detailsframe, column=("name", "ref", "dose", "nooftablet", "lot", "issuedate", "expdate", "doseperday", "sideeffect", "furtherinfo", "bloodpressure", "patientid", "nhsnumber", "storageadvice", "medication", "patientname"), xscrollcommand=Scrollbar_x.set, yscrollcommand=Scrollbar_y.set)
        Scrollbar_x.pack(side=BOTTOM, fill=X)
        Scrollbar_y.pack(side=RIGHT, fill=Y)

        Scrollbar_x=ttk.Scrollbar(command=self.hospital_table.xview)
        Scrollbar_y=ttk.Scrollbar(command=self.hospital_table.yview)

        self.hospital_table.heading("name", text="Name of tablet")
        self.hospital_table.heading("ref", text="Reference No.")
        self.hospital_table.heading("dose", text="Dose")
        self.hospital_table.heading("nooftablet", text="No. of tablet")
        self.hospital_table.heading("lot", text="Lot")
        self.hospital_table.heading("issuedate", text="Issue Date")
        self.hospital_table.heading("expdate", text="Exp Date")
        self.hospital_table.heading("doseperday", text="Dose per day")
        self.hospital_table.heading("sideeffect", text="Side Effect")
        self.hospital_table.heading("furtherinfo", text="Further Information")
        self.hospital_table.heading("bloodpressure", text="Blood Pressure")
        self.hospital_table.heading("patientid", text="Patient ID")
        self.hospital_table.heading("nhsnumber", text="NHS Number")
        self.hospital_table.heading("storageadvice", text="Storage Advice")
        self.hospital_table.heading("medication", text="Medication")
        self.hospital_table.heading("patientname", text="Patient Name")
        self.hospital_table["show"] = "headings"
        self.hospital_table.pack(fill=BOTH, expand=1)


        self.hospital_table.column("name", width=85)
        self.hospital_table.column("ref", width=85)
        self.hospital_table.column("dose", width=50)
        self.hospital_table.column("nooftablet", width=85)
        self.hospital_table.column("lot", width=40)
        self.hospital_table.column("issuedate", width=85)
        self.hospital_table.column("expdate", width=60)
        self.hospital_table.column("doseperday", width=85)
        self.hospital_table.column("sideeffect", width=85)
        self.hospital_table.column("furtherinfo", width=85)
        self.hospital_table.column("bloodpressure", width=85)
        self.hospital_table.column("patientid", width=70)
        self.hospital_table.column("nhsnumber", width=85)
        self.hospital_table.column("storageadvice", width=85)
        self.hospital_table.column("medication", width=85)
        self.hospital_table.column("patientname", width=85)

        self.hospital_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fatch_data()


    #=================function declaration===========================
    def save_prescription_data(self):
        if self.nameoftablet.get() == "" or self.ref.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn=mysql.connector.connect(host="localhost", user="root", password="Ankit@121", database="sarthak", auth_plugin='mysql_native_password')
                my_cursor=conn.cursor()
                my_cursor.execute("insert into hopit values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                    self.nameoftablet.get(),
                    self.ref.get(),
                    self.dose.get(),
                    self.nooftablet.get(),
                    self.lot.get(),
                    self.issuedate.get(),
                    self.expdate.get(),
                    self.doseperday.get(),
                    self.sideeffect.get(),
                    self.furtherinfo.get(),
                    self.bloodpressure.get(),
                    self.patientid.get(),
                    self.nhsnumber.get(),
                    self.storageadvice.get(),
                    self.medication.get(),
                    self.patientname.get()
                ))
                conn.commit()
                self.fatch_data()
                conn.close()
                messagebox.showinfo("Success", "Data saved successfully!")
            except Exception as e:
                messagebox.showerror("Database Error", f"Failed to save data: {str(e)}")

    def update_data(self):
        if self.nameoftablet.get() == "" or self.ref.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn=mysql.connector.connect(host="localhost", user="root", password="Ankit@121", database="sarthak", auth_plugin='mysql_native_password')
                my_cursor=conn.cursor()
                my_cursor.execute("update hopit set Dose=%s, no_of_tablet=%s, lot=%s, issue_Date=%s, Exp_date=%s, dose_per_day=%s, side_effect=%s, further_information=%s, blood_pressure=%s, patient_id=%s, nhs_number=%s, storage_advice=%s, medication=%s, patient_name=%s where name_of_tablet=%s and reference_no=%s", (
                    self.dose.get(),
                    self.nooftablet.get(),
                    self.lot.get(),
                    self.issuedate.get(),
                    self.expdate.get(),
                    self.doseperday.get(),
                    self.sideeffect.get(),
                    self.furtherinfo.get(),
                    self.bloodpressure.get(),
                    self.patientid.get(),
                    self.nhsnumber.get(),
                    self.storageadvice.get(),
                    self.medication.get(),
                    self.patientname.get(),
                    self.nameoftablet.get(),
                    self.ref.get()
                ))
                conn.commit()
                self.fatch_data()
                conn.close()
                messagebox.showinfo("Success", "Data updated successfully!")
            except Exception as e:
                messagebox.showerror("Database Error", f"Failed to update data: {str(e)}")

    def delete_data(self):
        if self.nameoftablet.get() == "" or self.ref.get() == "":
            messagebox.showerror("Error", "Please select a record to delete")
        else:
            try:
                conn=mysql.connector.connect(host="localhost", user="root", password="Ankit@121", database="sarthak", auth_plugin='mysql_native_password')
                my_cursor=conn.cursor()
                my_cursor.execute("delete from hopit where name_of_tablet=%s and reference_no=%s", (
                    self.nameoftablet.get(),
                    self.ref.get()
                ))
                conn.commit()
                self.fatch_data()
                conn.close()
                messagebox.showinfo("Success", "Record deleted successfully!")
            except Exception as e:
                messagebox.showerror("Database Error", f"Failed to delete data: {str(e)}")

    def clear_data(self):
        self.nameoftablet.set("")
        self.ref.set("")
        self.dose.set("")
        self.nooftablet.set("")
        self.lot.set("")
        self.issuedate.set("")
        self.expdate.set("")
        self.doseperday.set("")
        self.sideeffect.set("")
        self.furtherinfo.set("")
        self.bloodpressure.set("")
        self.patientid.set("")
        self.nhsnumber.set("")
        self.storageadvice.set("")
        self.medication.set("")
        self.patientname.set("")
        self.txtPrescription.delete("1.0", END)

    def fatch_data(self):
        conn=mysql.connector.connect(host="localhost", user="root", password="Ankit@121", database="sarthak", auth_plugin='mysql_native_password')
        my_cursor=conn.cursor()
        my_cursor.execute("select * from hopit")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.hospital_table.delete(*self.hospital_table.get_children())
            for row in rows:
                self.hospital_table.insert("", END, values=row)
        conn.commit()
        conn.close()


    def get_cursor(self, event=""):
        cursor_row=self.hospital_table.focus()
        content=self.hospital_table.item(cursor_row)
        row=content["values"]
        self.nameoftablet.set(row[0])
        self.ref.set(row[1])
        self.dose.set(row[2])
        self.nooftablet.set(row[3])
        self.lot.set(row[4])
        self.issuedate.set(row[5])
        self.expdate.set(row[6])
        self.doseperday.set(row[7])
        self.sideeffect.set(row[8])
        self.furtherinfo.set(row[9])
        self.bloodpressure.set(row[10])
        self.patientid.set(row[11])
        self.nhsnumber.set(row[12])
        self.storageadvice.set(row[13])
        self.medication.set(row[14])
        self.patientname.set(row[15])


    def iPrescriptionData(self):
        self.txtPrescription.insert(END, f"Name of Tablet:\t{self.nameoftablet.get()}\n")
        self.txtPrescription.insert(END, f"Reference No.:\t{self.ref.get()}\n")
        self.txtPrescription.insert(END, f"Dose:\t{self.dose.get()}\n")
        self.txtPrescription.insert(END, f"No of Tablet:\t{self.nooftablet.get()}\n")
        self.txtPrescription.insert(END, f"Lot:\t{self.lot.get()}\n")
        self.txtPrescription.insert(END, f"Issue Date:\t{self.issuedate.get()}\n")
        self.txtPrescription.insert(END, f"Exp Date:\t{self.expdate.get()}\n")
        self.txtPrescription.insert(END, f"Dose per day:\t{self.doseperday.get()}\n")
        self.txtPrescription.insert(END, f"Side Effect:\t{self.sideeffect.get()}\n")
        self.txtPrescription.insert(END, f"Further Information:\t{self.furtherinfo.get()}\n")
        self.txtPrescription.insert(END, f"Blood Pressure:\t{self.bloodpressure.get()}\n")
        self.txtPrescription.insert(END, f"Patient ID:\t{self.patientid.get()}\n")
        self.txtPrescription.insert(END, f"NHS Number:\t{self.nhsnumber.get()}\n")
        self.txtPrescription.insert(END, f"Storage Advice:\t{self.storageadvice.get()}\n")
        self.txtPrescription.insert(END, f"Medication:\t{self.medication.get()}\n")
        self.txtPrescription.insert(END, f"Patient Name:\t{self.patientname.get()}\n")

    def idelete_data(self):
        if self.nameoftablet.get() == "" or self.ref.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn=mysql.connector.connect(host="localhost", user="root", password="Ankit@121", database="sarthak", auth_plugin='mysql_native_password')
                my_cursor=conn.cursor()
                my_cursor.execute("delete from hopit where name_of_tablet=%s and reference_no=%s", (self.nameoftablet.get(), self.ref.get()))
                conn.commit()
                self.fatch_data()
                conn.close()
                messagebox.showinfo("Success", "Data deleted successfully!")
            except Exception as e:
                messagebox.showerror("Database Error", f"Failed to delete data: {str(e)}")
    
    def iclear_data(self):
        self.nameoftablet.set("")
        self.ref.set("")
        self.dose.set("")
        self.nooftablet.set("")
        self.lot.set("")
        self.issuedate.set("")
        self.expdate.set("")
        self.doseperday.set("")
        self.sideeffect.set("")
        self.furtherinfo.set("")
        self.bloodpressure.set("")
        self.patientid.set("")
        self.nhsnumber.set("")
        self.storageadvice.set("")
        self.medication.set("")
        self.patientname.set("")

    def iexit(self):
        iexit = messagebox.askyesno("Hospital Management System", "Do you want to exit?")
        if iexit > 0:
            root.destroy()
            return

    



root=Tk()
ob=Hospital(root)
root.mainloop()
