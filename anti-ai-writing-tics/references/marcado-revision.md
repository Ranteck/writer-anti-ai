# Marcado de revisión

Activar este módulo cuando el usuario necesite inspeccionar cambios en Markdown,
especialmente en Obsidian. Mantener una correspondencia visible entre original y
reemplazo sin convertir el documento de trabajo en la versión final.

## Convenciones

### Inserciones

Envolver únicamente el texto nuevo:

```markdown
El archivo conserva ==dos índices preparados en momentos distintos==.
```

No resaltar el párrafo entero si sólo cambió una cláusula. Incluir puntuación
dentro del resaltado sólo cuando también sea parte de la inserción.

### Reformulaciones

Colocar el original en un callout colapsado inmediatamente antes de la nueva
versión:

```markdown
> [!quote]- Antes
> En este sentido, es importante señalar que el archivo no es neutral, sino que
> constituye una mediación fundamental.

==Las decisiones de catalogación determinan qué documentos puede recuperar una
búsqueda.==
```

Conservar en el callout la redacción exacta, incluidos errores y puntuación. No
usar puntos suspensivos para ocultar una parte modificada. Para originales de
varios párrafos, repetir `>` en cada línea y preservar una línea citada vacía:

```markdown
> [!quote]- Antes
> Primer párrafo original.
>
> Segundo párrafo original.

==Primer párrafo nuevo.==

==Segundo párrafo nuevo.==
```

### Eliminaciones puras

Usar un callout sin reemplazo cuando sea importante aprobar la supresión:

```markdown
> [!quote]- Antes — se propone eliminar
> A modo de conclusión, cabe destacar lo ya expuesto.
```

Si el usuario sólo pide una versión revisada con cambios visibles, evitar llenar
el documento con callouts para artículos, comas o correcciones tipográficas.
Agrupar microcambios con la reformulación sustantiva correspondiente.

## Flujo de trabajo

1. Conservar una copia o historial recuperable del original fuera del marcado.
2. Aplicar callouts a reemplazos sustantivos e `==…==` a inserciones.
3. Mantener sin marcar el contexto que no cambió.
4. Explicar fuera del documento las decisiones globales sólo si aportan a la
   revisión.
5. Obtener aprobación o resolver observaciones.
6. Generar una copia limpia para exportación.

No anidar resaltados dentro de callouts ni callouts dentro de listas complejas si
el renderizador no los soporta. En tablas Markdown, presentar original y cambio
fuera de la tabla o usar una tabla de revisión separada.

## Compatibilidad

`==resaltado==` es una extensión común, no parte del Markdown básico. Mantenerla
cuando el editor la renderice o el usuario la solicite. Si el destino no la
admite, acordar otra convención, como comentarios HTML o un diff, sin cambiarla
silenciosamente.

Los callouts `> [!quote]-` dependen del renderizador de Obsidian. En un editor
genérico aparecerán como citas de bloque legibles, pero quizá no colapsables.

## Limpieza para publicar

Retirar el andamiaje en este orden:

1. Eliminar todos los bloques `> [!quote]- Antes` y sus líneas citadas.
2. Quitar únicamente los delimitadores `==`, conservando el texto interior.
3. Buscar restos de `[!quote]`, encabezados «Antes» y pares `==` incompletos.
4. Revisar espacios y saltos de párrafo creados al borrar callouts.
5. Ejecutar el panopticon sobre la versión limpia.

Ejemplo:

```markdown
<!-- revisión -->
> [!quote]- Antes
> Asimismo, el catálogo ordena las consultas.

==El catálogo también determina el orden de las consultas.==

<!-- publicable -->
El catálogo también determina el orden de las consultas.
```

## Lista de control

- Verificar que cada callout contenga el original exacto.
- Resaltar sólo material nuevo o reformulado.
- Evitar marcado excesivo para correcciones mecánicas.
- Confirmar compatibilidad con el editor de destino.
- Entregar una versión limpia cuando el texto vaya a exportarse o publicarse.
- Buscar y eliminar todo andamiaje transitorio en la copia final.

