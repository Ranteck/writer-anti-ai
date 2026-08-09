---
name: anti-ai-writing-tics
description: >-
  This skill should be used proactively whenever the user asks to write or edit
  academic, essay, or other long-form prose. It helps write prose that does not
  sound generic or AI-written, reduce AI writing tics, sound more human, and
  "escribir sin que se note que es IA" or "reducir tics de IA en la escritura",
  even when the user does not explicitly request this skill by name.
---

# Anti-AI Writing Tics

Mejorar prosa propia o legítimamente editable sin prometer evasión de detectores.
Eliminar automatismos reconocibles, preservar la precisión y sostener una voz
compatible con el propósito del texto.

## Activación y límites

Activar el núcleo en toda redacción o edición de prosa académica, ensayística o
de largo formato. Aplicarlo también ante pedidos como «reescribí este apartado»,
«mejorá el tono», «hacelo sonar más humano» o «evitá que parezca texto de IA».

Tratar «más humano» como un objetivo editorial: variar decisiones sintácticas,
eliminar fórmulas prefabricadas y ajustar la fuerza de las afirmaciones. No
garantizar resultados frente a detectores ni optimizar para engañarlos.

Rechazar la producción destinada a plagio académico o suplantación. Ofrecer en
su lugar edición transparente, ayuda para citar, esquema, retroalimentación o
explicación. Asumir autoría legítima salvo señales claras en contrario.

## Flujo operativo

1. Identificar género, lector, extensión, tesis y restricciones explícitas.
2. Determinar si hacen falta citas, perfil de voz o marcado de revisión.
3. Redactar o editar con el núcleo anti-tics activo desde la primera versión.
4. Revisar por sección, no como suma de párrafos aislados.
5. Ejecutar el panopticon cuando haya un archivo disponible y examinar cada
   hallazgo en contexto; tratar sus conteos como señales, nunca como un gate.
6. Entregar texto limpio o con marcado transitorio según el pedido.

## Núcleo anti-tics: siempre activo

### Disciplinar la puntuación

Administrar dos puntos y rayas con un cupo consciente por sección. No reiniciar
el cupo en cada párrafo ni insertar una raya para dar énfasis automático a toda
aclaración. Preferir punto, coma, paréntesis o una oración nueva cuando expresen
mejor la relación lógica.

Usar como regla predeterminada más de dos apariciones combinadas de raya y dos
puntos con función conectora dentro de una sección como señal para revisar y
reformular. No contar en ese umbral enumeraciones necesarias ni citas. Ajustarlo
según la extensión y el género; es una señal editorial, no un límite absoluto.

Evitar secuencias que conviertan cada párrafo en anuncio y explicación:

```text
Débil: El problema es claro: la categoría —tal como suele definirse— no alcanza.
Mejor: La definición habitual de la categoría no alcanza para este caso.
```

### Dosificar la antítesis binaria

Limitar las construcciones «no X, sino Y» y «no es X; es Y» a una o dos
por sección. Reservarlas para contrastes que realmente organicen el argumento.
Reformular las demás mediante declaración directa, concesión, causa,
subordinación, «no X, pero Y», inversión o pregunta-respuesta.

```text
Débil: No es una excepción, sino una consecuencia del método.
Directa: Es una consecuencia del método.
Concesiva: Aunque parece excepcional, se desprende del método.
```

### Medir las afirmaciones

Modalizar los movimientos interpretativos propios cuando la evidencia no
autorice certeza: «sugiere», «permite leer», «parece indicar», «cabe interpretar».
Mantener directas las constataciones verificables. Evitar tanto la grandilocuencia
como la acumulación defensiva de «quizá», «podría» y «de algún modo».

Suprimir andamiaje autorreferencial innecesario como «el caso que estudiamos» o
«esta sección mostrará». Formular el contenido en lugar de anunciarlo. Vigilar
la repetición del mismo sintagma nominal en oraciones contiguas; usar un
pronombre inequívoco, elipsis o una reformulación real.

### Aplicar cupo cero a muletillas

Eliminar «cabe destacar», «es importante señalar», «sin lugar a dudas», «en
conclusión», «en definitiva», «en suma», «por consiguiente», «por ende»,
«asimismo», «de igual manera», «de igual forma», «en este sentido» y «en última
instancia». Admitirlas sólo cuando sean el objeto explícito del análisis.

No sustituir una muletilla por otra. Reconstruir la relación concreta entre las
oraciones: causa, contraste, continuidad, ejemplo, consecuencia o cierre llano.

Leer `references/nucleo-anti-tics.md` al revisar una sección extensa, resolver
casos dudosos, elegir una reformulación o consultar la lista negra completa.

## Submódulos condicionales

### Citas y fuentes académicas

Activar cuando el texto use bibliografía, citas, notas o atribuciones. Mantener
las menciones de autores en torno al 10-15 % del texto como máximo, salvo que el
género exija una revisión bibliográfica. Preferir la cita muda: formular la
afirmación y añadir `(Apellido, año)`. Nombrar al autor en la oración sólo cuando
su identidad o posición sea parte del argumento.

No fusionar terminología ajena con el tema propio como si el concepto híbrido
perteneciera a la fuente. No glosar mecánicamente cada cita. No inventar datos
bibliográficos; insertar `[VERIFICAR: dato o fuente pendiente]`.

Leer `references/citas-academicas.md` siempre que este submódulo se active.

### Perfil de voz

Activar únicamente cuando el usuario defina un perfil o aporte un texto de
referencia. Extraer apertura concreta o abstracta, forma del período,
adjetivación, tiempos y persona, bisagras, ironía o lítote y tipo de cierre.
Usar por defecto una mezcla orientativa de 70-80 % de rasgos observados y 20-30
% de intervención editorial; aceptar otra proporción si se solicita.

Imitar patrones de alto nivel sin copiar frases distintivas. Pedir o marcar más
muestra cuando la evidencia sea insuficiente.

Leer `references/perfil-de-voz.md` siempre que este submódulo se active.

### Marcado de revisión

Activar cuando el usuario solicite seguimiento de cambios o prefiera aprobar
ediciones, o cuando el destino sea un renderizador compatible con
`==resaltado==`. Envolver inserciones en `==resaltado==`. Para una reformulación,
colocar el original en un callout colapsado y la versión nueva debajo:

```markdown
> [!quote]- Antes
> Texto original.

==Texto reformulado.==
```

Tratar el marcado como andamiaje transitorio y retirarlo antes de publicar o
exportar. Leer `references/marcado-revision.md` cuando se solicite este modo.

## Panopticon

Ejecutar desde cualquier directorio con Python 3:

```bash
python /ruta/al/skill/scripts/panopticon.py documento.md
```

Escanear sólo los últimos `N` párrafos de contenido con:

```bash
python /ruta/al/skill/scripts/panopticon.py --section-only N documento.md
```

Interpretar una salida como:

```text
¶03  dospuntos:1  raya:2  no-sino:1  muletilla:1  | Vista previa…
```

Revisar únicamente los párrafos impresos. No perseguir cero dos puntos o cero
rayas de manera mecánica; evaluar densidad y función dentro de la sección. Una
ejecución correcta devuelve código 0 incluso con hallazgos y no imprime nada si
el texto está limpio. El script excluye los encabezados: revisar manualmente los
dos puntos de los títulos junto con el resto de la sección.

## Criterios de cierre por sección

- Confirmar que el argumento avanza sin anuncios vacíos ni cierre epigramático
  automático.
- Revisar si hay más de dos rayas y dos puntos conectores combinados por sección,
  sin contar enumeraciones ni citas, y ajustar ese umbral orientativo al género.
- Mantener como máximo una o dos antítesis binarias justificadas.
- Ajustar certeza y modalidad a la evidencia disponible.
- Eliminar muletillas de la lista negra y repeticiones nominales contiguas.
- Verificar todas las fuentes o conservar marcadores `[VERIFICAR: …]` visibles.
- Aplicar el perfil sólo con muestra suficiente y sin copiar formulaciones.
- Retirar callouts y `==resaltados==` antes de la versión publicable.

## Recursos

- `references/nucleo-anti-tics.md`: diagnóstico profundo, menú completo de
  reformulación, lista negra y ejemplos del núcleo siempre activo.
- `references/citas-academicas.md`: integración, atribución, verificación y
  errores conceptuales al trabajar con fuentes.
- `references/perfil-de-voz.md`: método para extraer y aplicar un perfil de voz.
- `references/marcado-revision.md`: protocolo de inserciones, reemplazos y
  limpieza del marcado Markdown.
- `scripts/panopticon.py`: contador portátil por párrafo.
