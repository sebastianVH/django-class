from django.shortcuts import render, redirect
from inventory.models import Product

# Create your views here.
def listado_productos(request):
    #logica para obtener nuestros productos
    productos = Product.objects.all()
    return render(request,'listado.html',{ 'lista_productos' : productos })
    #SELECT * FROM inventory_products
    
def crear_producto(request):

    nombre_producto = request.POST['name']
    precio_producto = request.POST['price']
    stock_producto = request.POST['stock']
    
    producto = Product(name=nombre_producto, price=precio_producto, stock=stock_producto)
    producto.save()
    #logica para obtener los datos y crear un producto en la base de datos
    return redirect('/inventario/listado')

def editar_producto(request,id):
    
    producto = Product.objects.get(id=id)
    nuevo_nombre = request.POST['name']
    nuevo_precio = request.POST['price']
    nuevo_stock = request.POST['stock']
   
    producto.name = nuevo_nombre
    producto.price = nuevo_precio
    producto.stock = nuevo_stock
    producto.save()
    
    return redirect('/inventario/listado')

def editar_via_template(request,id):
    producto = Product.objects.get(id=id)
    return render(request,'editar.html', { 'producto': producto })

def borrar_registro(req,id):
    producto = Product.objects.get(id=id)
    producto.delete()
    return redirect('/inventario/listado')