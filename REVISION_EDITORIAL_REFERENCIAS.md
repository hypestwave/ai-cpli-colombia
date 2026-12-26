# Revisión editorial y bibliográfica

## Alcance realizado

- Se extrajo el texto del DOCX final y se identificaron 50 referencias numeradas, cada una con un DOI.
- Se cotejó el listado con los metadatos de Crossref y el archivo curado local. 41 registros devolvieron metadatos completos en la consulta realizada. Siete registros DOI de libros/capítulos devolvieron respuestas sin campos de título útiles en la API; esto no demuestra que sean inválidos. Dos DOI de arXiv dieron 404 en Crossref; el DOI `10.48550/arXiv.2005.14165` sí resolvió en doi.org a arXiv. Crossref no es el registro para esos DOI.
- El reporte técnico está en `AUDITORIA_REFERENCIAS_CROSSREF.txt`; `audit_refs.py` reproduce la extracción del DOCX y la consulta a Crossref.

## Correcciones bibliográficas que conviene aplicar

1. **Mosse (2004):** Crossref devuelve el título completo *Is Good Policy Unimplementable? Reflections on the Ethnography of Aid Policy and Practice*. La referencia del manuscrito omite el subtítulo.
2. **Barelli (2012):** el registro del DOI devuelve el subtítulo “developments and challenges ahead”; incorporarlo para que coincida con la fuente editorial.
3. **Prno y Slocombe (2012):** el título completo incluye “Perspectives from governance and sustainability theories”.
4. **Boillat y Berkes (2013):** el registro añade “Indigenous Knowledge as a Resource for Adaptive Capacity”.
5. **Whyte (2018):** el título registrado es *Indigenous science (fiction) for the Anthropocene...*; conservar los paréntesis.
6. **Mehrabi et al.:** el DOI de ACM registra publicación en 2022; verificar si la revista adoptará año de publicación en línea o del fascículo antes de fijar 2021/2022.
7. **Brown et al. y Bommasani et al.:** son preprints arXiv; presentarlos expresamente como preprints con repositorio, identificador y DOI, no como artículos de revista.

## Problemas de citación y método detectados

- El texto cita el Convenio 169 de la OIT, declaraciones de Naciones Unidas, la Sentencia T-129/2011, la Ley 1581/2012 y datos censales, pero la bibliografía final anuncia que excluye fuentes normativas e institucionales por no tener DOI. Para una presentación académica esto deja citas y afirmaciones sin referencias completas. Añadir esas fuentes oficiales aunque no tengan DOI.
- En metodología, Braun y Clarke (2006) se usa como apoyo a PRISMA. Es una fuente de análisis temático; para PRISMA deben citarse Page et al. (2021) y/o Moher et al. (2009), ya incluidos.
- La revisión se llama “sistemática”, pero el documento necesita reportar números de resultados, duplicados, selección y exclusión, fechas exactas de búsqueda, estrategia reproducible por base de datos y un flujo PRISMA. Sin esos elementos, reformular como revisión de alcance/narrativa o completar el método.
- La afirmación sobre la proyección de Jensen Huang en CES 2024 necesita una fuente primaria y el contexto exacto; de lo contrario, quitarla o atenuarla.
- Hay afirmaciones amplias sobre 115 pueblos indígenas, afectación de territorios y ausencia de legislación de soberanía de datos que requieren fuentes oficiales específicas y una fecha de corte.

## Idoneidad temática de las 50 fuentes

El corpus está bien alineado en cuatro grupos: CPLI/FPIC y conflicto extractivo; conocimiento y justicia ambiental indígena; soberanía de datos; gobernanza y evaluación de IA. Las fuentes metodológicas (PRISMA, scoping y análisis temático) son pertinentes si el método se reporta con transparencia. Brown/Bommasani son preprints de modelos fundacionales y sirven como contexto técnico, pero no sustentan por sí solos afirmaciones de despliegue de LLM/RAG ni capacidades predictivas. Para esas afirmaciones conviene añadir evidencia de evaluación empírica y limitar el lenguaje donde no haya resultados directos.

## Estado y siguiente versión

Este documento registra los hallazgos de la auditoría inicial. La revisión editorial y de citas se aplicó en `versiones/AI_CPLI_Colombia_v1.1_revision_citas.docx`; sus cambios, límites y fuentes pendientes están en `AUDITORIA_VERSION_1.1.md`. La versión 1.1 reduce afirmaciones no verificables, agrega fuentes institucionales sin DOI y delimita el alcance metodológico. La maquetación todavía requiere revisión visual cuando haya un renderizador de DOCX disponible.
