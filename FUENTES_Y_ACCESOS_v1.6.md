# Fuentes que sustituyen registros previos y accesos locales — versión 1.6

## Estado global del corpus

- **50 referencias académicas con DOI único** en el DOCX; las 50 tienen cita autor-año en el cuerpo.
- **42 DOI se conservan** de la lista que aparece en la auditoría Crossref anterior. Esa auditoría es histórica y corresponde al conjunto anterior; no se volvió a ejecutar exitosamente para esas 42.
- **8 DOI actuales se incorporaron después de aquella auditoría** y se cotejaron con páginas editoriales, DOI o repositorios.
- **8 DOI del conjunto anterior ya no están en la bibliografía vigente**. Se retiraron con sus referencias anteriores; no se presentan como fuentes actuales.
- **7 referencias legales, jurisprudenciales o institucionales** usan URL oficial y no DOI. No se les asignó DOI porque no corresponde.
- Los artículos completos de los 8 DOI incorporados están en la carpeta local en tres casos (Lewis, Lei y Zúñiga Delgado). Para los otros cinco hay accesos `.url`, sin PDF local. Stilgoe ya estaba en la lista anterior; en esta iteración se agregó su acceso `.url`.

La auditoría automatizada de Crossref más reciente fue limitada por tasa y no generó un cotejo nuevo integral. La auditoría previa informó 41 registros con metadatos completos, siete libros/capítulos sin campos de título útiles en Crossref y dos DOI de arXiv que Crossref no resolvió como registros propios. Un fallo de Crossref no equivale a un DOI inválido. Esta diferencia queda registrada para evitar confundir DOI presente, metadata de Crossref y PDF local.

| Referencia | DOI | Archivo local / estado |
|---|---|---|
| Guerrero Millan, Nissen y Pschetz (2024), CHI | [10.1145/3613904.3642598](https://doi.org/10.1145/3613904.3642598) | Acceso editorial/repositorio en `51 - Guerrero Millan et al 2024 - DOI 10.1145-3613904.3642598.url`; no hay PDF local. |
| Menzies (2026), *American Ethnologist* | [10.1111/amet.70081](https://doi.org/10.1111/amet.70081) | Acceso editorial en `52 - Menzies 2026 - DOI 10.1111-amet.70081.url`; no hay PDF local. |
| Penton et al. (2026), *Conservation Science and Practice* | [10.1111/csp2.70331](https://doi.org/10.1111/csp2.70331) | Acceso editorial en `53 - Penton et al 2026 - DOI 10.1111-csp2.70331.url`; no hay PDF local. |
| Prehn et al. (2026), *Journal of Sociology* | [10.1177/14407833261460137](https://doi.org/10.1177/14407833261460137) | Acceso editorial en `54 - Prehn et al 2026 - DOI 10.1177-14407833261460137.url`; no hay PDF local. |
| Robinson et al. (2022), *Ecology and Society* | [10.5751/ES-13747-270436](https://doi.org/10.5751/ES-13747-270436) | Acceso editorial en `55 - Robinson et al 2022 - DOI 10.5751-ES-13747-270436.url`; no hay PDF local. |
| Lewis et al. (2020), NeurIPS | [10.48550/arXiv.2005.11401](https://doi.org/10.48550/arXiv.2005.11401) | PDF local `32 - Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks.pdf`; el registro previo con DOI arXiv incorrecto fue reemplazado. |
| Zúñiga Delgado et al. (2024), *Revista Estudios de Políticas Públicas* | [10.5354/0719-6296.2024.74624](https://doi.org/10.5354/0719-6296.2024.74624) | PDF abierto local `56 - Zuniga Delgado et al 2024 - DOI 10.5354-0719-6296.2024.74624.pdf`. |
| Lei et al. (2025), *Resources, Conservation and Recycling* | [10.1016/j.resconrec.2025.108310](https://doi.org/10.1016/j.resconrec.2025.108310) | PDF del repositorio local `57 - Lei et al (2025) - Water use of data center workloads.pdf`. |

## DOI retirados del conjunto anterior

Estos identificadores aparecen en la auditoría de una versión anterior, pero **no están en las referencias de v1.6**:

- `10.1016/j.xinn.2021.100179`
- `10.1017/9781009325844`
- `10.1038/nature14539`
- `10.1186/s41018-020-00072-6`
- `10.1371/journal.pmed.1000097`
- `10.4324/9780203413845`
- `10.4337/9781843765486`
- `10.48550/arXiv.2005.14165`

El DOI vigente de Lewis et al. para el trabajo de RAG es `10.48550/arXiv.2005.11401`; no es el mismo preprint que `10.48550/arXiv.2005.14165`.

El acceso de Stilgoe et al. (2013), que ya estaba en el corpus anterior, se dejó como atajo DOI en `58 - Stilgoe et al 2013 - DOI 10.1016-j.respol.2013.05.008.url`; no hay PDF local.

El texto usa cada fuente según su alcance: casos indígenas australianos no se presentan como evidencia de Colombia; el estudio Masewal no se presenta como caso de IA; la fuente sobre agua no se usa para estimar el consumo del flujo ETL del autor; y la intervención de Menzies no se describe como una evaluación de sistemas.
