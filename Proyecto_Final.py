import tkinter as tk
from tkinter import ttk, messagebox

def crear_registro():
    r = tk.Toplevel(bg="#eef2f3")
    r.title("Registro"); r.geometry("500x580")
    tk.Label(r, text="Registro de Usuario", font=("Arial",22,"bold"), bg="#eef2f3").pack(pady=20)

    f = tk.Frame(r, bg="white", bd=2, relief="groove"); f.pack(padx=20,pady=20)
    labels = ["Nombre","Apellido","Edad","Correo","Documento"]
    entries = {}

    for i,t in enumerate(labels):
        tk.Label(f, text=t+":", font=("Arial",12)).grid(row=i, column=0, padx=10,pady=10, sticky="e")
        e = tk.Entry(f, font=("Arial",12), width=25); e.grid(row=i,column=1)
        entries[t] = e

    tk.Label(f, text="Tipo Doc:", font=("Arial",12)).grid(row=5,column=0, sticky="e", pady=10)
    tipo = ttk.Combobox(f, values=["CC","TI","CE","Pasaporte"], state="readonly", width=22)
    tipo.set("Seleccione"); tipo.grid(row=5,column=1)

    def ingresar():
        nombre, apellido = entries["Nombre"].get(), entries["Apellido"].get()
        edad, correo, doc = entries["Edad"].get(), entries["Correo"].get(), entries["Documento"].get()

        if not all([nombre,apellido,edad,correo,doc]) or tipo.get()=="Seleccione":
            return messagebox.showwarning("Error","Complete todos los campos.")
        if not edad.isdigit() or int(edad)<=0: return messagebox.showwarning("Edad","Edad inválida.")
        if not doc.isdigit(): return messagebox.showwarning("Doc","Documento inválido.")

        r.destroy(); abrir_sistema(nombre, apellido)

    tk.Button(r, text="Ingresar", bg="#2b7cff", fg="white",
              font=("Arial",14), width=20, command=ingresar).pack(pady=20)


def abrir_sistema(nombre, apellido):
    s = tk.Toplevel(bg="#e6e6e6")
    s.title("SOS"); s.geometry("900x600")
    tk.Label(s, text=f"Bienvenido {nombre} {apellido}",
             font=("Arial",20,"bold"), bg="#e6e6e6").pack(pady=20)

    res = tk.StringVar()
    frame = tk.Frame(s, bg="white", bd=2, relief="ridge")
    frame.place(relx=0.5, rely=0.55, anchor="center", width=650, height=500)

    tk.Label(frame, text="🚨 Sistema de Emergencias",
             font=("Arial",20,"bold"), bg="white").pack(pady=20)

    servicios = ttk.Combobox(frame, values=["Policía","Ambulancia","Bomberos"],
                             state="readonly", width=25)
    servicios.set("Seleccione un servicio"); servicios.pack(pady=10)

    def enviar():
        t = servicios.get()
        if "Seleccione" in t: return res.set("Debe seleccionar un servicio.")
        res.set("Procesando...")
        s.after(900, lambda: res.set(
            f"⚠️ EMERGENCIA ENVIADA\n\nServicio: {t}\n"
            "📍 Lat: 4.710989\nLong: -74.072090\n\n🟢 Solicitud enviada."
        ))

    tk.Button(frame, text="Enviar Alerta SOS", bg="#cc4444", fg="white",
              font=("Arial",13,"bold"), command=enviar).pack(pady=10)

    tk.Button(frame, text="Cancelar", bg="#555", fg="white",
              command=lambda: res.set("🔴 Alerta cancelada.")
              ).pack(pady=10)

    tk.Label(frame, textvariable=res, bg="white",
             font=("Arial",12), justify="left").pack(pady=20)


def abrir_registro():
    v.destroy()
    crear_registro()


v = tk.Tk()
v.title("Bienvenido"); v.geometry("500x300"); v.config(bg="#d8e3e7")
tk.Label(v, text="Bienvenido a nuestro Sistema de Emergencias",
         font=("Arial",18,"bold"), bg="#d8e3e7").pack(pady=40)
tk.Button(v, text="Continuar", font=("Arial",14),
          bg="#2b7cff", fg="white", width=15, command=abrir_registro).pack(pady=20)
v.mainloop()
