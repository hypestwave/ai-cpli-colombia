# Auditoría de manuscrito y fuentes — versión 1.6 (EGGP, Universidad de Chile)

Fecha de verificación: 27 de diciembre de 2026
Documento: `versiones/AI_CPLI_Colombia_v1.6_EGGP_UChile_anonimizado.docx`

## Resultado editorial

La versión 1.6 conserva el hilo del artículo: incidencia de la IA en relaciones entre conocimiento, territorio y autoridad; límites del uso de sistemas en consulta previa; experiencia colombiana que el autor reporta alrededor del ONCPLI, un flujo ETL con apoyo de IA y POA minero-energéticos; y contraste acotado con experiencias de cuidado territorial en Australia. Distingue consulta previa (CPLI en el uso del artículo) de consentimiento libre, previo e informado (CLPI) y no atribuye al sistema efectos comunitarios medidos.

Se corrigió una atribución institucional: la Circular Externa 12 de 2024 fue emitida por la Agencia Nacional de Defensa Jurídica del Estado (ANDJE). La ANLA aloja la ficha informativa, pero no es la entidad autora. También se corrigieron la autoría bibliográfica, la primera mención de ANDJE y DANE, y la puntuación de una cita APA.

## Comprobación de citas y referencias

- La bibliografía contiene 50 publicaciones académicas con DOI únicos. Las 50 aparecen citadas en el cuerpo del manuscrito. El conteo programático de la versión 1.6 es de aproximadamente 8.542 palabras, incluyendo bibliografía; el contador de Word/LibreOffice debe prevalecer al preparar el envío.
- Incluye además siete referencias normativas, jurisprudenciales o institucionales con URL oficial. No se les asignó DOI cuando la fuente no lo tiene.
- La extracción verificó 50 DOI únicos y cobertura de cita autor-año para cada referencia. Los detalles de DOI conservados, incorporados y retirados, además del acceso local, están desglosados en `FUENTES_Y_ACCESOS_v1.6.md`.
- El informe local previo `Referentes - Articulos rev/AUDITORIA_REFERENCIAS_CROSSREF.txt` documenta una consulta a 50 DOI de una versión anterior: 41 devolvieron metadatos completos; siete DOI de libros o capítulos no devolvieron campos de título útiles en Crossref; dos DOI de arXiv no pertenecían a ese registro de Crossref. La comparación con v1.6 da 42 DOI conservados y ocho incorporados; ocho identificadores del conjunto anterior dejaron de usarse. Esos resultados incompletos de Crossref no se interpretaron como DOI inválidos.
- Durante esta actualización se intentó repetir la consulta automatizada de los 50 DOI, pero Crossref respondió con limitación de tasa. Por eso esta versión no presenta ese intento como una auditoría integral nueva. Los ocho DOI incorporados respecto del corpus de la auditoría anterior se cotejaron individualmente con páginas editoriales, DOI o repositorios. Solo Lewis, Lei y Zúñiga Delgado cuentan con PDF local; Guerrero Millan, Menzies, Penton, Prehn y Robinson tienen accesos `.url`, sin copia PDF local.

### Pertinencia y alcance de los referentes incorporados

- Guerrero Millan et al. (2024) aporta una lente situada sobre cosmovisión de datos y autodeterminación Masewal; el propio texto aclara que no es un despliegue de IA.
- Menzies (2026) es una intervención antropológica breve sobre protocolos y autoridad indígena, no un estudio empírico de una herramienta.
- Penton et al. (2026) y Robinson et al. (2022) documentan experiencias diferentes de monitoreo ecológico indígena en Australia, con gobierno o coproducción indígena. Se usan como casos comparados, no como evidencia directa de resultados en Colombia.
- Prehn et al. (2026) aporta un marco de gobernanza de datos e IA indígena; no valida el flujo ETL del autor.
- Lei et al. (2025) revisa determinantes del uso de agua por cargas de centros de datos; no permite estimar la huella de este flujo ni atribuir consumos a una comunidad colombiana.
- Lewis et al. (2020) es la publicación sobre RAG en NeurIPS; el DOI arXiv correcto es `10.48550/arXiv.2005.11401`. El DOI `10.48550/arXiv.2005.14165` que figuraba en la lista previa corresponde a otro preprint y se reemplazó.
- Stilgoe et al. (2013), conservado desde la lista anterior, apoya el marco de innovación responsable.
- Zúñiga Delgado et al. (2024) aporta análisis de política minera colombiana 2010–2014 y no se extrapola a todos los POA actuales.

Los artículos completos no están todos guardados como PDF local: algunos sitios editoriales no ofrecieron acceso al texto completo en la comprobación. Los DOI y accesos editoriales/repositorios quedan en `Referentes - Articulos rev/`; los PDFs de Lei et al. y Zúñiga Delgado et al. sí están en la carpeta. No se sustituyó acceso editorial por copias de procedencia incierta.

## Verificación de afirmaciones oficiales

- La cifra de 1.905.617 personas que se autorreconocieron como indígenas en el CNPV 2018 coincide con la infografía oficial del DANE.
- La Sentencia T-129 de 2011 trata, entre otros asuntos, carretera, interconexión eléctrica y concesiones mineras con potencial de afectación a comunidades Embera-Katío. La SU-123 de 2018 distingue los niveles de participación y los casos de afectación intensa que requieren consentimiento. El manuscrito evita afirmar que toda consulta exige consentimiento.
- La página oficial del ONCPLI describe su cobertura de POA, normas, jurisprudencia y publicaciones. El texto separa esa plataforma de la experiencia ETL + IA que relata el autor; esa experiencia no se presenta como función oficial de Akubadaura ni como despliegue evaluado.
- Se corrigió la referencia de la Circular 12/2024 para identificar como autora a la ANDJE, según la página que la publica en el portal de ANLA.

## Adecuación a la convocatoria de la Universidad de Chile

La convocatoria REGGP V25_N48 cierra el 15 de enero de 2027, acepta trabajos en Word, exige APA 7 y limita a 9.000 palabras incluyendo notas y bibliografía, con Times New Roman 12. La versión 1.6 queda por debajo del límite según conteo programático; el total puede variar con el contador de Word, por lo que se debe comprobar en Word/LibreOffice antes de cargar.

La revista solicita estructura IMRaD en la preselección, revisión doble ciego, y declaración metodológica del uso de IA con herramienta y finalidad. La versión incluye una declaración de uso de OpenAI Codex (GPT-6), retira identificadores explícitos y su estructura sigue introducción/marco, metodología, resultados, discusión y conclusiones. El relato singular del autor sobre el ETL + IA puede permitir inferencias indirectas; la anonimización no es absoluta y debe revisarse antes del envío. Publicación adelantada con DOI está prevista para artículos aceptados y editados; no garantiza aceptación ni un DOI antes de completar el proceso editorial.

## Límites que deben mantenerse visibles

1. La biblioteca local no conserva una bitácora completa de búsqueda, deduplicación, cribado y exclusión. El manuscrito no se llama revisión sistemática ni declara cumplimiento PRISMA.
2. El relato sobre el flujo ETL + IA, el trabajo actual en una fundación y los POA proviene del autor. No se dispone en el expediente revisado de especificaciones, bitácoras, evaluaciones, actas ni entrevistas independientes.
3. No se evaluaron precisión, cobertura, accesibilidad, errores, desempeño predictivo ni consumos materiales del flujo.
4. Antes de enviar, el autor debe confirmar afiliación, ORCID, coautoría, originalidad y exclusividad, financiamiento, conflictos de interés y cualquier declaración ética o de disponibilidad de materiales.

## Decisión recomendada

REGGP es la primera opción por idioma, tema de gobernanza pública latinoamericana y cercanía del cierre. La contribución debe presentarse como análisis documental temático y reflexión situada, con límites explícitos. Si se pretende presentarla como investigación empírica original, hace falta evidencia de campo y una metodología de selección documental reproducible que no puede inventarse desde el expediente disponible.
