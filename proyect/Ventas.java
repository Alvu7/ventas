import java.util.Scanner;

public class Ventas {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String[][] ventas = new String[100][4]; 
        int totalVentas = 0;

        while (true) {
            System.out.println("\n--- MENÚ DE VENTAS ---");
            System.out.println("1. Crear nueva venta");
            System.out.println("2. Listar ventas");
            System.out.println("3. Buscar por ID");
            System.out.println("4. Modificar venta");
            System.out.println("5. Eliminar venta");
            System.out.println("6. Calcular ingreso total");
            System.out.println("7. Salir");
            System.out.print("Seleccione una opción: ");
            int opcion = sc.nextInt();
            sc.nextLine(); 

            switch (opcion) {
                case 1:
                    if (totalVentas < ventas.length) {
                        System.out.print("ID: ");
                        ventas[totalVentas][0] = sc.nextLine();
                        System.out.print("Producto: ");
                        ventas[totalVentas][1] = sc.nextLine();
                        System.out.print("Cantidad: ");
                        ventas[totalVentas][2] = sc.nextLine();
                        System.out.print("Precio unitario: ");
                        ventas[totalVentas][3] = sc.nextLine();
                        totalVentas++;
                        System.out.println("Venta agregada.");
                    } else {
                        System.out.println("Límite de ventas alcanzado.");
                    }
                    break;

                case 2:
                    System.out.println("LISTA DE VENTAS");
                    for (int i = 0; i < totalVentas; i++) {
                        if (ventas[i][0] != null) {
                            System.out.println("ID: " + ventas[i][0] +
                                    ", Producto: " + ventas[i][1] +
                                    ", Cantidad: " + ventas[i][2] +
                                    ", Precio: " + ventas[i][3]);
                        }
                    }
                    break;

                case 3:
                    System.out.print("Ingrese ID a buscar: ");
                    String buscarId = sc.nextLine();
                    boolean encontrado = false;
                    for (int i = 0; i < totalVentas; i++) {
                        if (ventas[i][0] != null && ventas[i][0].equals(buscarId)) {
                            System.out.println("ID: " + ventas[i][0] +
                                    ", Producto: " + ventas[i][1] +
                                    ", Cantidad: " + ventas[i][2] +
                                    ", Precio: " + ventas[i][3]);
                            encontrado = true;
                            break;
                        }
                    }
                    if (!encontrado) {
                        System.out.println("Venta no encontrada.");
                    }
                    break;
            }
        }
    }
}

    


        

   
 