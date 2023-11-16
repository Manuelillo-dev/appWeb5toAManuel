from flask import Flask, redirect, render_template, request, session, url_for 
from modelo.Dao import Categoria, Producto, Usuario, db #junto al paso 7

#Gestion de Usuarios
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import timedelta
#Bootstrap
from flask_bootstrap import Bootstrap
app=Flask(__name__)# crear el objeto instancia para acceder a la aplicacion de de flask

#Start Bootstrap
Bootstrap(app)

#BD
#4
app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:root@localhost/tienda_5toa_2023'
#5
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

prods=[
    ('Raton', 200, ' raton inalambrico para pc'),
    ('Gato', 2500, ' gato hidraulico para automovil'),
    ('Perro', 500, ' mascota de uso domestico'),
    ('Computadora', 1000,'laptop HP')
]

usuarios = {'admin@gmail.com':'123','pedro@gmail.com':'456','juan@gmail.com':'789'}

#Gestion de Usuarios
app.secret_key='Cl4v3' #Se la puedes cambiar si gustas
login_manager=LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message='Sesion expirada' #Se lo puedes cambiar
login_manager.login_message_category="info"

@login_manager.user_loader
def cargarUsuario(id):
    return Usuario.query.get(int(id))

#URLS definidas para el control de usuario
@app.before_request
def before_request():
    session.permanent = True
    app.permanent_session_lifetime=timedelta(minutes=10)

@app.route('/') # registrando ruta raiz
def raiz():
    return render_template('inicio.html')

@app.route('/menuGral') # registrando ruta raiz
def menuGral():
    return render_template('menuGeneral.html')

@app.route ('/registrarme', methods=['get','post'])
def regUsuario():
    if request.method=='POST':
        user=Usuario()
        user.nombre=request.form['nombre']
        user.correo=request.form['correo']
        user.contrasena=request.form['contrasena']
        user.tipo=request.form['tipo']
        user.agregar()
        return redirect(url_for('login'))
    return render_template('/regUsuario.html')

@app.route('/login', methods=['post', 'get']) 
def login():
    msg=''
    if request.method=='POST':
        correo=request.form['correo']
        contrasena=request.form['contrasena']
                                            #Validar usuario con diccionario
                                            # try:
                                            #     contra=usuarios[correo]
                                            #     if contra==contrasena:
                                            #         return redirect(url_for('mostrarProductos'))
                                            #     msg='datos incorrectos'
                                            # except KeyError:
                                            #     msg='datos incorrectos'
                                                #validar usuario con BD
        user=Usuario()
        user=user.validar(correo, contrasena)
        if user != None:
            login_user(user)
            return redirect(url_for('menuGral'))
        msg='datos incorrectos'
    return render_template('login.html', msg=msg)
                                            #correo=request.form['correo']
                                            #contrasena=request.form['contrasena']
                                            #pos=0
                                            #for u in usuarios:
                                            #    if correo == u and contrasena==contrasenas[pos]:
                                            #        return redirect(url_for('mostrarProductos')) 
                                            #    pos = pos+1
                                            # return render_template('login.html', msg=msg)

#registrando rutas (urls)

@app.route('/cerrarSesion')
@login_required #Decorador para validar inicio de sesion
def cerrarSesion():
    logout_user() #Decorador para cerrar sesion
    return redirect(url_for('login')) #Nombre de la vista o funcion que carga el inicio de sesion

@app.route('/productos')
@login_required #Decorador para validar inicio de sesion (Sin iniciar sesion no se puede acceder a productos)
def mostrarProductos():
    prod=Producto()
    prods=prod.consultaGeneral()
    return render_template('productos.html', prods=prods) 

#ejemplo de ruta dinamica
@app.route ('/producto/<int:idProd>')
@login_required
def detalleProd(idProd):
    prod=Producto()
    prod=prod.consultaIndividual(idProd)
    return render_template('detalleProducto.html', prod=prod)

@app.route('/actualizarProd/<int:idProd>', methods=['post','get'])
@login_required
def actProd(idProd):
    prodMod=Producto()
    if request.method=='POST':
        prodMod.idProd=idProd
        prodMod.nombre=request.form['nombreP']
        prodMod.precio=request.form['precioP']
        prodMod.descripcion=request.form['descripcionP']
        prodMod.actualizar()
        return redirect(url_for('mostrarProductos'))
    prodMod=prodMod.consultaIndividual(idProd)
    return render_template('actProducto.html', prod=prodMod)

@app.route('/eliminarProd/<int:idProd>', methods=['post','get'])
@login_required
def elimProd(idProd):
    prodE=Producto()
    prodE=prodE.consultaIndividual(idProd)
    if request.method=='POST':
        prodE.eliminar()
        return redirect(url_for('mostrarProductos'))
    return render_template('elimProducto.html', prod=prodE)

@app.route ('/regProd')
@login_required
def registrarProd():
    cat=Categoria()
    cats = cat.consultaGeneral()
    return render_template('productoNuevo.html', cats = cats)

@app.route ('/guardarProd', methods=['post'])
@login_required
def guardarProd():
    #prodNvo=(nom, prec, desc)
    #prods.append(prodNvo)
    prodNvo=Producto()
    prodNvo.nombre=request.form['nombreP']
    prodNvo.precio=request.form['precioP']
    prodNvo.descripcion=request.form['descripcionP']
    prodNvo.foto=request.files['foto'].stream.read()
    prodNvo.idCategoria=request.form['categoria']
    prodNvo.agregar()
    return redirect(url_for('mostrarProductos'))

@app.route('/consultarImgProd/<int:idProd>')
def imgProd(idProd):
    prod=Producto()
    return prod.consultarImagen(idProd)

#-------------Usuarios---------------------------------------

@app.route('/usuarios')
@login_required
def mostrarUsuarios():
    user=Usuario()
    users=user.consultaGeneral()
    return render_template('usuarios.html', users=users)

@app.route('/actualizarUser/<int:idUser>', methods=['post','get'])
def actUser(idUser):
    userMod=Usuario()
    if request.method=='POST':
        userMod.idUsuario=idUser
        userMod.nombre=request.form['nombreU']
        userMod.correo=request.form['correoU']
        userMod.contrasena=request.form['contrasenaU']
        userMod.actualizar()
        return redirect(url_for('mostrarUsuarios'))
    userMod=userMod.consultaIndividual(idUser)
    return render_template('actUser.html', user=userMod)

@app.route('/eliminarUser/<int:idUser>', methods=['post','get'])
def elimUser(idUser):
    userE=Usuario()
    userE=userE.consultaIndividual(idUser)
    if request.method=='POST':
        userE.eliminar()
        return redirect(url_for('mostrarUsuarios'))
    return render_template('elimUsuario.html', user=userE)

#------------imagen insertar---------------------------------- 

@app.route('/obtenerImagenP/<int:idProd>')
def consultaImgProd(idProd):
    prod=Producto()
    return prod.consultaImagen(idProd)

#hacer este modulo de python ejecutable
if __name__=='__main__':
    db.init_app(app) #7
    app.run(debug=True)# ejecutar la appWeb con el mode de depuracion habilitado
                       # el modo de depuracion es para que sea sensible a los cambios

