

class Articulo:

    def __init__(self, cod_art, nombre, stock_act, stock_min):
        self.cod_art = cod_art
        self.nombre = nombre
        self.stock_act = stock_act
        self.stock_min = stock_min
    
    def formato_matriz(self):
        return f"{self.cod_art:<6} | {self.nombre:<21} | {self.stock_act:<12} | {self.stock_min:<10}"
        
def inventario():
    art_1 = Articulo(1, "Funda de celular", 4, 20)
    art_2 = Articulo(2, "Adaptador OTG", 50, 10)
    art_3 = Articulo(3, "USB 32 GB", 4, 5)
    art_4 = Articulo(4, "Lápiz óptico", 20, 5)
    art_5 = Articulo(5, "Cable USB-C", 10, 2)
    lista_productos = [art_1, art_2, art_3, art_4, art_5]
    return lista_productos

def validar_stock(lista_productos):
    for producto in lista_productos:
        if producto.stock_act < producto.stock_min:
            cant_reabast = producto.stock_min - producto.stock_act
            print(f"El artículo {producto.nombre} está por debajo del stock mínimo. Stock actual: {producto.stock_act}. Stock mínimo: {producto.stock_min}. Se necesita reabastecer {cant_reabast} unidades.")

lista_inventario = inventario()

print("Código | Nombre del Artículo   | Stock Actual | Stock Mínimo")
for art in lista_inventario:
    print(art.formato_matriz())

validar_stock(lista_inventario)