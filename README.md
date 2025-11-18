# Arquitectura de Componentes de Software 

Este repositorio contiene la documentación técnica y la implementación del sistema basado en componentes desarrollado para POLIMARKET.  
El proyecto aplica principios de arquitectura de software centrados en modularidad, desacoplamiento, reutilización de componentes y exposición de servicios mediante APIs REST.

---

## 1. Descripción General del Proyecto

El objetivo principal es diseñar y construir un sistema compuesto por múltiples componentes independientes, cada uno representando una funcionalidad específica del negocio.  
Cada componente encapsula su lógica, garantiza un bajo acoplamiento y expone operaciones mediante servicios REST, permitiendo su integración con distintos clientes (web y móvil).

Este repositorio incluye diagramas, definición de componentes, documentación del diseño y las implementaciones desarrolladas.

---

## 2. Modelo de Datos

El modelo de datos define las entidades principales del negocio y las relaciones necesarias para soportar las funcionalidades de los componentes.  
La representación visual se encuentra en los diagramas incluidos en la carpeta `/docs/diagrams`.

---

## 3. Definición de Componentes

Los componentes están organizados por área funcional. Cada uno expone sus capacidades por medio de endpoints HTTP estandarizados.

### 3.1 Tabla de componentes y funcionalidades

| Área         | Componente        | Funcionalidad                               | Endpoint                          |
|--------------|------------------|----------------------------------------------|-----------------------------------|
| RRHH         | RRHHComp         | Autorizar vendedor                           | POST /rrhh/autorizar              |
| Ventas       | VentasComp       | Listar productos                             | GET /ventas/productos             |
| Ventas       | VentasComp       | Registrar venta                               | POST /ventas/pedidos              |
| Bodega       | BodegaComp       | Consultar stock                               | GET /bodega/stock/{sku}           |
| Bodega       | BodegaComp       | Registrar salida de productos                 | POST /bodega/salidas              |
| Proveedores  | ProveedoresComp  | Registrar compra                              | POST /proveedores/compras         |
| Proveedores  | ProveedoresComp  | Consultar proveedores                         | GET /proveedores/compras          |
| Entregas     | EntregasComp     | Generar orden de entrega                      | POST /entregas/orden              |
| Entregas     | EntregasComp     | Actualizar estado de entrega                  | PATCH /entregas/{id}              |

Este diseño garantiza alta cohesión y bajo acoplamiento entre módulos, facilitando su evolución independiente.

---

## 4. Arquitectura de Componentes

La arquitectura modular del sistema define cómo interactúan entre sí los componentes y cómo los diferentes clientes consumen los servicios REST expuestos.  
Los diagramas correspondientes se encuentran en `/docs/architecture`.

---

## 5. Implementación del Sistema

### 5.1 Componente de Proveedores

El componente de Proveedores fue el módulo principal implementado durante el proyecto. Gestiona la información relacionada con proveedores y compras.

**Tecnologías utilizadas:**
- Java JDK 21  
- Apache Tomcat 10  
- SQL Express 2022  
- Exposición de servicios REST  
- Ejecución local: `http://localhost:8085`

Este componente funciona como proveedor de datos para los clientes web y móvil.

---

### 5.2 Cliente Web

El cliente web consume los servicios REST del componente Proveedores y permite consultar información desde otra aplicación externa.

**Tecnologías utilizadas:**
- Java JDK 21  
- Apache Tomcat 11  
- MariaDB  
- Ejecución local: `http://localhost:8088`

---

### 5.3 Cliente Móvil

El cliente móvil permite consultar proveedores desde un entorno Android, consumiendo directamente los servicios del componente Proveedores.

**Tecnologías utilizadas:**
- Android  
- Android Studio  
- Consumo de API REST

El repositorio incluye un video demostrativo del funcionamiento de la aplicación.

---

## 6. Enfoque de Integración y Reutilización

La arquitectura valida el concepto de reutilización del software, ya que un único componente (Proveedores) es consumido por dos clientes distintos sin duplicar lógica.  
Esto permite mantener el código centralizado y reducir dependencias entre sistemas.

El sistema se diseñó bajo los principios de:
- Separación de responsabilidades  
- Modularidad  
- Reutilización  
- Interoperabilidad mediante REST  

---

## 7. Conclusiones

La arquitectura basada en componentes utilizada en este proyecto demuestra su utilidad al facilitar la construcción de sistemas escalables y mantenibles.  
Centralizar la lógica del negocio en componentes independientes y exponer sus funcionalidades a través de servicios REST permite integrar distintos clientes sin afectar la estructura interna del sistema.

Este modelo de diseño proporciona una base sólida para futuras ampliaciones y la incorporación de nuevos módulos sin generar acoplamiento innecesario.

---

## 8. Estructura del Repositorio

/docs
/architecture
/diagrams
/src
/components
/web-client
/mobile-client
/videos
README.md


---

## 9. Requisitos Técnicos

- Java JDK 21  
- Apache Tomcat 10 o superior  
- SQL Server Express 2022  
- MariaDB  
- Android Studio (para la aplicación móvil)

---

## 10. Cómo Ejecutar el Proyecto

1. Desplegar el componente Proveedores en Tomcat 10 (puerto 8085).  
2. Desplegar el cliente web en Tomcat 11 (puerto 8088).  
3. Configurar ambos proyectos para apuntar a los endpoints REST correctos.  
4. Ejecutar la aplicación móvil en Android Studio.  
5. Probar la consulta de proveedores desde ambos clientes.

---

## 11. Licencia

Este proyecto se desarrolla con fines académicos.
