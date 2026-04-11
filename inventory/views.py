from django.shortcuts import render, redirect
from inventory.models import Product,Category,Tags

# Create your views here.
def listado_productos(request):
    #logica para obtener nuestros productos
    productos = Product.objects.all()
    categorias = Category.objects.all()
    etiquetas = Tags.objects.all()
    return render(request,'listado.html',{ 'lista_productos' : productos, 'categorias': categorias, 'etiquetas': etiquetas })
    #SELECT * FROM inventory_products
    
def crear_producto(request):

    nombre_producto = request.POST['name']
    precio_producto = request.POST['price']
    stock_producto = request.POST['stock']
    #Para asociar una FK, no relacionamos directamente EL VALOR,sino LA INSTANCIA del Modelo de la relacion
    categoria_producto = request.POST['category_id']
    categoria = Category.objects.get(id=categoria_producto)
    
    #para los many to many, recibimos UNA LISTA DESDE EL POST
    tags_a_agregar = request.POST.getlist('tags')
    
    producto = Product(name=nombre_producto, price=precio_producto, stock=stock_producto, category=categoria)
    #PRIMERO CREAMOS EL PRODUCTO, Y LUEGO LE AGREGAMOS EL CAMPO MANY TO MANY
    producto.save() #PRIMERO GUARDAR, PARA Q EL PRODUCTO TENGA UN ID!!!
    producto.tags.set(tags_a_agregar)

    #logica para obtener los datos y crear un producto en la base de datos
    return redirect('/inventario/listado')

def editar_producto(request,id):
    
    producto = Product.objects.get(id=id)
    nuevo_nombre = request.POST['name']
    nuevo_precio = request.POST['price']
    nuevo_stock = request.POST['stock']
    nueva_categoria = request.POST['category_id']
    categoria_nueva = Category.objects.get(id=nueva_categoria)
    tags = request.POST.getlist('tags')
    
    producto.tags.set(tags)
    producto.name = nuevo_nombre
    producto.price = nuevo_precio
    producto.stock = nuevo_stock
    producto.category = categoria_nueva
    producto.save()
    
    return redirect('/inventario/listado')

def editar_via_template(request,id):
    producto = Product.objects.get(id=id)
    return render(request,'editar.html', { 'producto': producto })

def borrar_registro(req,id):
    producto = Product.objects.get(id=id)
    producto.delete()
    return redirect('/inventario/listado')

def crear_categoria(req):
    nombre_categoria = req.POST['name']
    categoria = Category(name=nombre_categoria)
    categoria.save()
    return redirect('/inventario/listado')

def crear_etiqueta(req):
    nombre_etiqueta = req.POST['name']
    etiqueta = Tags(name=nombre_etiqueta)
    etiqueta.save()
    return redirect('/inventario/listado')
    