from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Float, ForeignKey, Integer, String, BLOB #3
from sqlalchemy.orm import relationship

#Usuarios
from flask_login import UserMixin
import datetime

db = SQLAlchemy() #6

class Producto(db.Model):
    __tablename__='productos' #nombre de a tabla en la BD
    idProd=Column(Integer, primary_key=True)
    nombre=Column(String, unique=True)
    precio=Column(Float)
    descripcion=Column(String)
    foto=Column(BLOB)
    idCategoria=Column(Integer,ForeignKey('categorias.idCategoria'))
    categoria=relationship('Categoria', backref='productos',lazy='select')

    def consultaGeneral(self):
        return self.query.all()

    def consultaIndividual(self, id):
        return Producto.query.get(id)

    def agregar(self):
        db.session.add(self)
        db.session.commit()

    def actualizar(self):
        db.session.merge(self)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()

    def consultarImagen(self,id):
        return Producto.query.get(id).foto 
#---------------------------------------------------------------------------------------------------

class Usuario(UserMixin, db.Model):
    __tablename__='usuarios' #nombre de a tabla en la BD
    idUsuario=Column(Integer, primary_key=True)
    nombre=Column(String)
    correo=Column(String, unique=True)
    contrasena=Column(String)
    tipo=Column(String)

#Consultas a bases de datos 
    def consultaGeneral(self):
        return self.query.all()

    def consultaIndividual(self, id):
        return Usuario.query.get(id)
    
    def validar(self, email, contra):
        user=Usuario.query.filter(Usuario.correo==email).first()
        if user != None and user.contrasena==contra:
            return user
        return None 

#Editar usuarios
    def agregar(self):
        db.session.add(self)
        db.session.commit()

    def actualizar(self):
        db.session.merge(self)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()

     
    
    #Metodos para perfilamiento
    def is_authenticated(self):
        return True
    
    def is_activate(self):
        return True
    
    def is_anonymous(self):
        return False
    
    def get_id(self):
        return self.idUsuario
#---------------------------------------------------------------------------------------------------

class Categoria(db.Model):
    __tablename__='categorias' #nombre de a tabla en la BD
    idCategoria=Column(Integer, primary_key=True)
    nombre=Column(String)
    imagen=Column(BLOB)
    descripcion=Column(String)

    def consultaGeneral(self):
        return self.query.all()

    def consultaIndividual(self, id):
        return self.query.get(id)
    
    def actualizar(self):
        db.session.merge(self)
        db.session.commit()

    def eliminar(self):
        db.session.delete(self)
        db.session.commit()

    def agregar(self):
        db.session.add(self)
        db.session.commit()

    def consultarImagen(self, id):
        return self.consultaIndividual(id).imagen

    