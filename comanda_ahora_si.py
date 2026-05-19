valor_Pikachu_Roll = 4500
valor_Otaku_Roll = 5000
valor_Pulpo_Venenoso = 5200
valor_Anguila_Electrical = 4800

programa_activo = True

while programa_activo:
    cant_Pikachu = 0
    cant_Otaku = 0
    cant_Pulpo = 0
    cant_Anguila = 0

    menu_principal = True

    while menu_principal:
        comprando = True

        while comprando:
            print("\n" + "*" * 30)
            print(" DELIVERY SUSHI - MENÚ")
            print("*" * 30)
            print(f"1. Pikachu Roll        ${valor_Pikachu_Roll}")
            print(f"2. Otaku Roll          ${valor_Otaku_Roll}")
            print(f"3. Pulpo Venenoso Roll ${valor_Pulpo_Venenoso}")
            print(f"4. Anguila Eléctrica   ${valor_Anguila_Electrical}")
            print("5.  Terminar pedido y pagar ")
            print("*" * 30)

            opcion = input("Seleccione una opción (1 a 5): ")

            if opcion == "1":
                cant_Pikachu += 1
                print("¡Pikachu Roll agregado al pedido!")
            elif opcion == "2":
                cant_Otaku += 1
                print("¡Otaku Roll agregado al pedido!")
            elif opcion == "3":
                cant_Pulpo += 1
                print("¡Pulpo Venenoso Roll agregado al pedido!")
            elif opcion == "4":
                cant_Anguila += 1
                print("¡Anguila Eléctrica Roll agregado al pedido!")
            elif opcion == "5":
                print("\nProcesando pedido...")
                comprando = False
            else:
                print("Opción no válida. Por favor, marque del 1 al 5.")

        tiene_descuento = False
        validando_codigo = True
        volver_al_menu = False

        while validando_codigo:
            respuesta = input("\n¿Posee un código de descuento? (S/N): ").upper()

            if respuesta == "S":
                codigo = input("Ingrese su código de descuento: ")

                if codigo == "soyotaku":
                    print("¡Código aplicado con éxito! Obtienes un 10% de descuento.")
                    tiene_descuento = True
                    validando_codigo = False
                    menu_principal = False
                else:
                    print("Código no válido.")
                    opcion_error = input("Presione 'Enter' para reingresar o 'X' para volver al menú: ").upper()
                    if opcion_error == "X":
                        validando_codigo = False
                        volver_al_menu = True

            elif respuesta == "N":
                print("Continuando sin código de descuento.")
                validando_codigo = False
                menu_principal = False
            else:
                print("Opción no válida. Responda 'S' para Sí o 'N' para No.")

        if volver_al_menu:
            print("\nRegresando al menú manteniendo tus productos actuales...")
            continue

    total_productos = cant_Pikachu + cant_Otaku + cant_Pulpo + cant_Anguila
    subtotal = (cant_Pikachu * valor_Pikachu_Roll) + \
               (cant_Otaku * valor_Otaku_Roll) + \
               (cant_Pulpo * valor_Pulpo_Venenoso) + \
               (cant_Anguila * valor_Anguila_Electrical)

    if tiene_descuento:
        descuento = int(subtotal * 0.10)
    else:
        descuento = 0

    total_final = subtotal - descuento

    print("\n" + "*" * 30)
    print(f"TOTAL PRODUCTOS: {total_productos}")
    print("*" * 30)
    print(f"Pikachu Roll: {cant_Pikachu}")
    print(f"Otaku Roll: {cant_Otaku}")
    print(f"Pulpo Venenoso Roll: {cant_Pulpo}")
    print(f"Anguila Eléctrica Roll: {cant_Anguila}")
    print("*" * 30)
    print(f"Subtotal por pagar: ${subtotal}")
    print(f"Descuento por código: ${descuento}")
    print(f"TOTAL: ${total_final}")
    print("*" * 30)

    otro_pedido = input("\n¿Desea realizar otro pedido? (S/N): ").upper()
    if otro_pedido != "S":
        print("¡Gracias por utilizar el sistema de Delivery Sushi! Hasta pronto.")
        programa_activo = False