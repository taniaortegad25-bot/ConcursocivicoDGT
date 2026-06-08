import sqlite3


def crear_tablas():
   conexion = sqlite3.connect('concursoDGT.db')
   cursor = conexion.cursor()

   # tabla de Disciplinas (El ID se genera solo)
   cursor.execute("""
   CREATE TABLE IF NOT EXISTS Disciplinas (
      idDisciplina INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre TEXT NOT NULL,
      codigo TEXT NOT NULL
   )
   """)

   # Tabla de Alumnos
   cursor.execute("""
   CREATE TABLE IF NOT EXISTS Alumnos (
      idAlumno INTEGER PRIMARY KEY AUTOINCREMENT,
      matricula TEXT NOT NULL UNIQUE,
        nombre TEXT NOT NULL,
        nss TEXT NOT NULL,
        plantel TEXT NOT NULL,  
        calificacion INTEGER,
        idDisciplina INTEGER,
        FOREIGN KEY (idDisciplina) REFERENCES Disciplinas(idDisciplina)
   )
   """)

   conexion.commit()
   conexion.close()