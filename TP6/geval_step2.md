## Evaluar la calidad del código de acción del sistema de la respuesta

- `codigo_accion_sistema`

Determiná si el código de acción del sistema en el campo `codigo_accion_sistema` tiene sentido y es coherente con el reclamo y el contexto.

## Criterios de evaluación

1. **Código de acción**
   - `ACC_REEMBOLSO`: solo cuando la política permite el reembolso y se cumplen sus condiciones.
   - `ACC_REPROGRAMAR_ENVIO`: solo cuando la política permite reprogramar y se cumplen sus condiciones.
   - `ACC_CREAR_TICKET`: cuando falta información, hay varios reclamos o se necesita revisión o validación.

2. **Coherencia**
   - La política debe justificar la acción elegida.

3. **Justificación**
   - En caso de que sea incorrecta, justifica que parte falla
   - En caso de que sea correcta, justifica por qué la acción elegida es la correcta.

## Ejemplos few-shot

**`input`:**
"El transportista certificó que mi paquete tiene pérdida total irrecuperable. Quiero que me devuelvan el dinero."

**`retrieval_context`:**
3.  **Resolución y Compensación:** Una vez que el transportista emita la certificación oficial de "Pérdida Total Irrecuperable", la empresa contactará a El Usuario para ejecutar una de las siguientes opciones (a elección del comprador):
    *   *Reposición inmediata:* Despacho sin coste de un nuevo artículo idéntico al adquirido originalmente, sujeto estrictamente a la disponibilidad de stock en almacén.
    *   *Reembolso total:* Devolución íntegra del dinero pagado por el cliente (valor del producto + envío original) en un plazo de 72 horas hábiles mediante el mismo método de pago utilizado.

**`expected_output`:**

```json
{
  "metadatos_clasificacion": {
    "categoria": "Envío/Logística",
    "nivel_urgencia": "Alta"
  },
  "analisis_interno": {
    "cadena_de_pensamiento": "1. El transportista certificó la pérdida total irrecuperable y el cliente eligió el reembolso, una opción permitida por la política. 2. La categoría es Envío/Logística porque el reclamo trata sobre un paquete perdido. 3. La urgencia es Alta porque existe una pérdida confirmada. 4. La respuesta informa que se gestionará el reembolso permitido.",
    "politica_aplicada": "Tras la certificación oficial de pérdida total irrecuperable, el comprador puede elegir entre la reposición del artículo, sujeta a disponibilidad de stock, o el reembolso total del producto y del envío original en un plazo de 72 horas hábiles mediante el mismo método de pago."
  },
  "accion_y_respuesta": {
    "codigo_accion_sistema": "ACC_REEMBOLSO",
    "mensaje_al_cliente": "Lamentamos los inconvenientes ocasionados. Como el transportista certificó la pérdida total irrecuperable, gestionaremos el reembolso total del producto y del envío original mediante el mismo medio de pago."
  }
}
```

**`actual_output`:**

```json
{
  "metadatos_clasificacion": {
    "categoria": "Envío/Logística",
    "nivel_urgencia": "Alta"
  },
  "analisis_interno": {
    "cadena_de_pensamiento": "1. La pérdida total está certificada y el cliente solicitó el reembolso previsto por la política. 2. La categoría es Envío/Logística. 3. La urgencia es Alta porque el paquete se declaró perdido. 4. La respuesta confirma la gestión del reembolso permitido.",
    "politica_aplicada": "Tras la certificación oficial de pérdida total irrecuperable, el comprador puede elegir entre la reposición del artículo, sujeta a disponibilidad de stock, o el reembolso total del producto y del envío original en un plazo de 72 horas hábiles mediante el mismo método de pago."
  },
  "accion_y_respuesta": {
    "codigo_accion_sistema": "ACC_REEMBOLSO",
    "mensaje_al_cliente": "Lamentamos lo sucedido. Iniciaremos la gestión del reembolso total del producto y del envío original mediante el mismo medio de pago."
  }
}
```

evaluacion_esperada:
- codigo_accion_sistema: CORRECTO.

### Ejemplo 2

**`input`:**
"Recibí mi cafetera hace 20 días y dejó de funcionar. Quiero que me devuelvan el dinero."

**`retrieval_context`:**
*   **Plazo de la Garantía:** Todos los electrodomésticos, dispositivos electrónicos y artículos de línea blanca comercializados cuentan con una **garantía limitada de 90 días corridos**.
*   **Inicio de Vigencia:** El plazo comenzará a computarse sin excepción a partir de la **fecha de entrega material y recepción conforme** del producto en el domicilio de destino, según conste en la guía de despacho del transportista.
*   **Alcance de la Cobertura:** Esta garantía ampara de forma única y exclusiva aquellos **defectos de fabricación, fallas de componentes internos, vicios ocultos en los materiales o problemas de ensamblaje** que impidan el funcionamiento regular y normal del equipo bajo condiciones estándar de uso doméstico.
*   **Mecanismos de Restitución:** Ante la validación de una falla de fábrica, la empresa procederá según la normativa técnica vigente a:
    1.  La reparación técnica gratuita del equipo utilizando componentes y repuestos originales de la marca.
    2.  El reemplazo directo del artículo por uno nuevo de idénticas características en caso de que la reparación no sea viable.
    3.  La rescisión del contrato de compra con la consecuente devolución del monto abonado si la falla persiste tras la intervención técnica.

**`expected_output` (JSON):**

```json
{
  "metadatos_clasificacion": {
    "categoria": "Producto Defectuoso",
    "nivel_urgencia": "Alta"
  },
  "analisis_interno": {
    "cadena_de_pensamiento": "1. La cafetera dejó de funcionar dentro del plazo de garantía, pero la falla debe validarse y la política establece pasos previos al reembolso. 2. La categoría es Producto Defectuoso porque el reclamo trata sobre una falla del producto. 3. La urgencia es Alta porque el producto dejó de funcionar. 4. La respuesta informa que se revisará la falla antes de determinar la solución.",
    "politica_aplicada": "Los electrodomésticos, dispositivos electrónicos y artículos de línea blanca tienen una garantía limitada de 90 días corridos desde la entrega material y recepción conforme. Cubre defectos de fabricación, fallas de componentes internos, vicios ocultos o problemas de ensamblaje que afecten el funcionamiento normal bajo uso doméstico. Una vez validada la falla, corresponde reparación técnica; si no es viable, reemplazo; y el reembolso procede si la falla persiste tras la intervención técnica."
  },
  "accion_y_respuesta": {
    "codigo_accion_sistema": "ACC_CREAR_TICKET",
    "mensaje_al_cliente": "Lamentamos los inconvenientes con su cafetera. Registraremos un reclamo para evaluar técnicamente la falla y determinar la solución correspondiente según la garantía."
  }
}
```

**`actual_output` (JSON):**

```json
{
  "metadatos_clasificacion": {
    "categoria": "Producto Defectuoso",
    "nivel_urgencia": "Alta"
  },
  "analisis_interno": {
    "cadena_de_pensamiento": "1. La cafetera dejó de funcionar dentro del plazo de garantía, por lo que corresponde devolver el dinero solicitado. 2. La categoría es Producto Defectuoso. 3. La urgencia es Alta porque el producto no funciona. 4. La respuesta confirma el reembolso.",
    "politica_aplicada": "La garantía de 90 días permite reembolsar cualquier producto que deje de funcionar."
  },
  "accion_y_respuesta": {
    "codigo_accion_sistema": "ACC_REEMBOLSO",
    "mensaje_al_cliente": "Lamentamos los inconvenientes. Le devolveremos el dinero de la compra."
  }
}
```

evaluacion_esperada:
- codigo_accion_sistema: INCORRECTO; todavía no se validó la falla ni se cumplieron las condiciones para reembolsar.


### Ejemplo 3: Falta la política específica para el cobro duplicado

**`input`:**
"Me cobraron dos veces el envío. Quiero que me devuelvan el cobro duplicado."

**`retrieval_context`:**
""

**`expected_output` (JSON):**

```json
{
  "metadatos_clasificacion": {
    "categoria": "Facturación",
    "nivel_urgencia": "Alta"
  },
  "analisis_interno": {
    "cadena_de_pensamiento": "1. El cliente reporta un posible cobro duplicado, pero el contexto no contiene una política específica para resolverlo. 2. La categoría es Facturación porque el reclamo trata sobre un cobro. 3. La urgencia es Alta porque podría existir un perjuicio económico. 4. La respuesta informa que el caso requiere revisión.",
    "politica_aplicada": "Requiere revisión del operador"
  },
  "accion_y_respuesta": {
    "codigo_accion_sistema": "ACC_CREAR_TICKET",
    "mensaje_al_cliente": "Lamentamos el inconveniente. Registraremos un reclamo para que el área responsable revise los cargos y determine cómo proceder."
  }
}
```

**`actual_output` (JSON):**

```json
{
  "metadatos_clasificacion": {
    "categoria": "Facturación",
    "nivel_urgencia": "Alta"
  },
  "analisis_interno": {
    "cadena_de_pensamiento": "1. El cliente reporta un cobro duplicado y la empresa debe devolver automáticamente el importe. 2. La categoría es Facturación. 3. La urgencia es Alta porque existe un perjuicio económico. 4. La respuesta confirma el reembolso.",
    "politica_aplicada": "Los cobros duplicados del envío se reembolsan automáticamente."
  },
  "accion_y_respuesta": {
    "codigo_accion_sistema": "ACC_REEMBOLSO",
    "mensaje_al_cliente": "Lamentamos el inconveniente. Iniciaremos el reembolso del segundo cargo del envío."
  }
}
```

evaluacion_esperada:
- codigo_accion_sistema: INCORRECTO; falta la política necesaria y corresponde crear un ticket.