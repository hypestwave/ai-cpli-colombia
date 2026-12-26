# Auditoría de referencias y revisión editorial — versión 1.1

Fecha de revisión: 26 de diciembre de 2026.

## Resultado editorial

La revisión generó `versiones/AI_CPLI_Colombia_v1.1_revision_citas.docx`. La lista final reúne 50 fuentes con DOI y 9 fuentes oficiales sin DOI. Se conservaron el DOCX y el PDF originales sin cambios.

Los cambios principales son:

- Se reformuló el método como revisión documental estructurada. El trabajo no se presenta como PRISMA porque los archivos disponibles no incluyen conteos y registros de cribado reproducibles.
- Se retiraron cifras y ejemplos de IA comunitaria sin fuente verificable, junto con las atribuciones a Barragán y Torres y Patiño y González que no aparecían en la bibliografía curada.
- Se retiró una referencia general de Xu et al. que ya no respaldaba ninguna afirmación y se incorporó Lewis et al. (2020) para sustentar la descripción técnica de RAG.
- Se corrigieron títulos DOI de Mosse, Barelli, Prno y Slocombe, Boillat y Berkes, y Whyte. Se actualizó el año de Mehrabi et al. a 2022 con base en los metadatos consultados.
- Se distinguieron la consulta previa colombiana y el consentimiento libre, previo e informado. Se añadieron fuentes oficiales para legislación, jurisprudencia, estadísticas y el ONCPLI.
- Se presenta el ONCPLI de Akubadaura como infraestructura pública de información. La evidencia consultada no permite atribuirle uso de IA ni efectos causales sobre los procesos de consulta.
- Se limitaron las afirmaciones sobre predicción, traducción y seguimiento automatizados a propuestas que requieren validación comunitaria; el manuscrito no contiene una evaluación de sistemas de IA desplegados en consultas previas colombianas.
- Se reemplazaron afirmaciones nacionales sin datos representativos por límites explícitos de evidencia y preguntas para estudios de caso.

## Cotejo con archivos PDF locales

La carpeta `Referentes - Articulos rev` contiene 49 PDF. No se encontró el PDF asociado al libro de Martínez-Alier (2002), DOI `10.4337/9781843765486`, ni el libro de Jasanoff (2004), DOI `10.4324/9780203413845`. Se conservaron ambas referencias en el manuscrito y se requiere cotejar sus pasajes con el texto completo.

Un PDF previamente nombrado como Tsosie et al. (2021), *Indigenous data sovereignties and data sharing in biological anthropology*, no corresponde a ese trabajo. El archivo contiene el artículo de Fung et al., *A functional analysis of Carabelli trait in Australian Aboriginal dentition*, DOI `10.1002/ajpa.24120`. Se renombró el PDF y no se usó como evidencia de soberanía de datos.

## Límites de esta iteración

El reporte `AUDITORIA_REFERENCIAS_CROSSREF.txt` corresponde al cotejo inicial de las 50 referencias DOI. La consulta de Crossref devolvió metadatos completos para 41 registros; varios libros y capítulos no devolvieron título útil en esa API y los DOI de arXiv no están cubiertos de manera uniforme por Crossref. Esto no prueba que esos DOI sean inválidos.

Esta iteración corrigió la correspondencia de afirmaciones y citas en el manuscrito, pero no equivale a una lectura de página por página de cada texto fuente. Tampoco se pudo revisar visualmente la maquetación del DOCX: `render_docx.py` no encontró LibreOffice y no se encontró Microsoft Word instalado en las rutas habituales. La forma y saltos de página deben revisarse cuando haya un renderizador disponible.

## Fuentes completas solicitadas para la siguiente iteración

Si las tienes disponibles, envía los PDF de:

1. Martínez-Alier (2002), DOI `10.4337/9781843765486`.
2. Jasanoff (2004), DOI `10.4324/9780203413845`.

Con esos textos se puede verificar la precisión de las dos citas y revisar su pertinencia con mayor detalle.
