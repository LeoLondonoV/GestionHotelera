from datetime import datetime

class Cliente:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono


class ClienteHabitual(Cliente):
    descuento = 0.25


class ClienteEsporadico(Cliente):
    def __init__(self, nombre, direccion, telefono, desea_ofertas=False):
        super().__init__(nombre, direccion, telefono)
        self.desea_ofertas = desea_ofertas


class Habitacion:
    def __init__(self, numero, precio_base, foto):
        self.numero = numero
        self.precio_base = precio_base
        self.foto = foto
        self.disponible = True

    def mostrar_foto(self):
        print(f"Mostrando foto: {self.foto}")


class Sencilla(Habitacion):
    def __init__(self, numero, precio_base, foto, exterior=False):
        super().__init__(numero, precio_base, foto)
        self.exterior = exterior


class Doble(Habitacion):
    def __init__(self, numero, precio_base, foto, cama_matrimonial=True):
        super().__init__(numero, precio_base, foto)
        self.cama_matrimonial = cama_matrimonial


class Suite(Habitacion):
    def __init__(self, numero, precio_base, foto, banera=True, sauna=True, mirador=True):
        super().__init__(numero, precio_base, foto)
        self.banera = banera
        self.sauna = sauna
        self.mirador = mirador


class Reserva:
    def __init__(self, cliente, habitacion, fecha_entrada, dias):
        if dias <= 0:
            raise ValueError("Debe ingresar un número de días mayor a 0")

        self.cliente = cliente
        self.habitacion = habitacion
        self.fecha_entrada = fecha_entrada
        self.dias = dias

        precio = habitacion.precio_base * dias
        descuento = getattr(cliente, "descuento", 0)
        self.precio_total = precio * (1 - descuento)


class Hotel:
    def __init__(self, nombre, estrellas):
        self.nombre = nombre
        self.estrellas = estrellas
        self.habitaciones = []
        self.reservas = []

    def consultar_habitaciones(self, tipo="todas"):
        tipo = tipo.lower()

        disponibles = [h for h in self.habitaciones if h.disponible]

        if tipo == "sencilla":
            return [h for h in disponibles if isinstance(h, Sencilla)]
        elif tipo == "doble":
            return [h for h in disponibles if isinstance(h, Doble)]
        elif tipo == "suite":
            return [h for h in disponibles if isinstance(h, Suite)]
        elif tipo == "todas":
            return disponibles
        else:
            raise ValueError("Tipo inválido")

    def preguntar_precio(self, tipo):
        habitaciones = self.consultar_habitaciones(tipo)
        return [(h.numero, h.precio_base) for h in habitaciones]

    def reservar_habitacion(self, numero, cliente, fecha, dias):
        habitacion = next((h for h in self.habitaciones if h.numero == numero), None)

        if not habitacion or not habitacion.disponible:
            return None

        reserva = Reserva(cliente, habitacion, fecha, dias)
        self.reservas.append(reserva)
        habitacion.disponible = False
        return reserva

    def cambiar_precio(self, tipo, nuevo_precio):
        contador = 0
        for h in self.habitaciones:
            if (
                (tipo == "sencilla" and isinstance(h, Sencilla)) or
                (tipo == "doble" and isinstance(h, Doble)) or
                (tipo == "suite" and isinstance(h, Suite))
            ):
                h.precio_base = nuevo_precio
                contador += 1
        return contador


if __name__ == "__main__":
    hotel = Hotel("Hilton", 5)

    hotel.habitaciones = [
        Sencilla(1, 50, "sencilla1.jpg", exterior=True),
        Sencilla(2, 50, "sencilla2.jpg"),
        Doble(3, 80, "doble1.jpg", cama_matrimonial=True),
        Suite(4, 150, "suite1.jpg", banera=True, sauna=True, mirador=True),
    ]

    cliente1 = ClienteHabitual("Alex", "Calle 18 Cra 70", "3102585463")
    cliente2 = ClienteEsporadico("John", "Calle 65 Cra 30", "3206055842", desea_ofertas=True)

    r1 = hotel.reservar_habitacion(1, cliente1, datetime.now(), 2)
    r2 = hotel.reservar_habitacion(3, cliente2, datetime.now(), 3)

    if r1:
        print(f"Reserva habitual: ${r1.precio_total:.2f}")
    if r2:
        print(f"Reserva esporádico: ${r2.precio_total:.2f}")
        
    while True:
        print("\nMenú:")
        print("1 = Listar habitaciones disponibles")
        print("2 = Consultar precios")
        print("3 = Consultar descuento habituales")
        print("4 = Reservar habitación")
        print("5 = Cambiar precio")
        print("0 = Salir")

        opt = input("Opción: ").strip()

        if opt == "0":
            break

        elif opt == "1":
            t = input("Tipo (sencilla/doble/suite/todas): ").strip().lower()
            try:
                habitaciones = hotel.consultar_habitaciones(t)
                print([h.numero for h in habitaciones])
            except ValueError as e:
                print(e)

        elif opt == "2":
            t = input("Tipo (sencilla/doble/suite/todas): ").strip().lower()
            try:
                print(hotel.preguntar_precio(t))
            except ValueError as e:
                print(e)

        elif opt == "3":
            print(f"Descuento habitual: {ClienteHabitual.descuento * 100}%")

        elif opt == "4":
            try:
                num = int(input("Número habitación: "))
                nombre = input("Nombre cliente: ")
                direccion = input("Dirección: ")
                telefono = input("Teléfono: ")

                tipo_cliente = input("¿Es habitual? (s/n): ").strip().lower()
                dias = int(input("Días de estadía: "))

                if tipo_cliente == "s":
                    cliente = ClienteHabitual(nombre, direccion, telefono)
                else:
                    desea_ofertas = input("¿Desea recibir ofertas? (s/n): ").strip().lower() == "s"
                    cliente = ClienteEsporadico(nombre, direccion, telefono, desea_ofertas)

                reserva = hotel.reservar_habitacion(num, cliente, datetime.now(), dias)

                if reserva:
                    print(f"Habitación {num} reservada por ${reserva.precio_total:.2f}")
                else:
                    print("No se pudo reservar (no existe o no está disponible)")

            except ValueError:
                print("Entrada inválida")

        elif opt == "5":
            try:
                t = input("Tipo (sencilla/doble/suite): ").strip().lower()
                p = float(input("Nuevo precio: "))
                c = hotel.cambiar_precio(t, p)
                print(f"Actualizados {c} habitaciones")
            except ValueError as e:
                print(e)

        else:
            print("Opción inválida")