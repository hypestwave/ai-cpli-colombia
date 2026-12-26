from pathlib import Path
import unicodedata

from docx import Document


ROOT = Path(__file__).parent
SOURCE = ROOT / "versiones" / "AI_CPLI_Colombia_v1.3_IA_cosmovision_territorio.docx"
OUTPUT = ROOT / "versiones" / "AI_CPLI_Colombia_v1.4_armonia_argumental.docx"


def fold(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    return "".join(char for char in value if not unicodedata.combining(char)).casefold()


doc = Document(SOURCE)


def find(prefix: str):
    matches = [p for p in doc.paragraphs if fold(p.text).startswith(fold(prefix))]
    if len(matches) != 1:
        raise ValueError(f"Expected one paragraph for {prefix!r}; found {len(matches)}")
    return matches[0]


def replace(prefix: str, value: str) -> None:
    paragraph = find(prefix)
    if paragraph.runs:
        paragraph.runs[0].text = value
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(value)


def remove(prefix: str) -> None:
    paragraph = find(prefix)
    paragraph._element.getparent().remove(paragraph._element)


# Define the Colombian consultation acronym once, then keep consultation and consent distinct.
find("El artículo tiene cuatro objetivos:").insert_paragraph_before(
    "Para mantener el alcance terminológico, CPLI designa aquí la consulta previa, libre e informada como proceso de participación; CLPI designa el consentimiento libre, previo e informado. No se usan como sinónimos: la consulta corresponde a los supuestos de afectación directa y el consentimiento se reserva a los casos previstos en el marco jurídico.",
    style="Normal",
)

# Reduce repeated explanations of Indigenous data sovereignty and connect principles to design decisions.
replace(
    "Los datos sobre territorio, autoridades, lenguas y relaciones comunitarias no son recursos abiertos por defecto.",
    "Los datos sobre territorio, autoridades, lenguas y relaciones comunitarias no son recursos abiertos por defecto. La soberanía de datos indígenas exige autoridad colectiva sobre su creación, interpretación, acceso, almacenamiento, reutilización y retiro. Esto comprende dos ámbitos que deben mantenerse distinguidos: los registros públicos sobre un POA y los conocimientos que una comunidad produce o comparte bajo protocolos propios. La publicidad de un expediente no convierte los saberes relacionados en información libre de cualquier uso ulterior (Carroll et al., 2020; Kukutai & Taylor, 2016; Rainie et al., 2019; Walter & Suina, 2019; Prehn et al., 2026).",
)
replace(
    "El concepto de soberanía de datos indígenas (Indigenous Data Sovereignty) emerge",
    "En sistemas de IA, la gobernanza debe intervenir antes del diseño y durante cada etapa: quién decide qué no se recopila, quién valida las categorías, qué salidas pueden circular y quién puede detener un uso secundario. La participación no se reduce a consultar a las comunidades después de fijar el sistema ni a incorporarlas únicamente como usuarias; cada pueblo define la forma de autoridad que considera adecuada (Carroll et al., 2020; Kukutai & Taylor, 2016; Tuhiwai Smith, 2021; Prehn et al., 2026).",
)
replace(
    "Los principios de IA4People —beneficencia, no maleficencia, autonomía, justicia y explicabilidad—",
    "Los principios de IA4People —beneficencia, no maleficencia, autonomía, justicia y explicabilidad— y los marcos de innovación responsable ofrecen preguntas para anticipar efectos, reflexionar sobre supuestos, incluir a quienes pueden resultar afectados y responder a daños. Por sí solos no garantizan resultados éticos: deben traducirse en responsabilidades, vías de impugnación y autoridad comunitaria para limitar o detener usos (Floridi et al., 2018; Stilgoe et al., 2013; Mittelstadt, 2019).",
)
remove("La soberanía de datos indígenas convierte la participación en autoridad sobre creación")

# Harmonize the discussion around mechanism, professional standpoint, comparative evidence, and limits.
replace(
    "La posición del autor permite observar un aspecto que una lectura centrada solo en el modelo puede pasar por alto:",
    "La relación minero-energética tiene dos escalas: una herramienta puede organizar información para examinar un POA, mientras que la infraestructura que ejecuta IA demanda electricidad y agua, con consumos que varían según eficiencia, refrigeración, fuente eléctrica y contexto local (Lei et al., 2025). La formación electromecánica del autor, su preparación en energías renovables y su vínculo con GRIDEN ofrecen una perspectiva técnica para formular ambas preguntas; no acreditan efectos experimentados por comunidades ni permiten estimar la huella del flujo ETL + IA que reporta. La evaluación de pertinencia requiere investigación participativa bajo acuerdos definidos con los pueblos, no solo experiencia profesional (Fals Borda, 1987; Tuhiwai Smith, 2021).",
)
remove("La trayectoria profesional del autor —ingeniería electromecánica")
replace(
    "La tensión central es concreta: al normalizar datos, una herramienta puede hacer que un expediente complejo",
    "La tensión central es concreta: al normalizar datos, una herramienta puede hacer que un expediente complejo sea más fácil de buscar y, en el mismo paso, borrar diferencias de lengua, autoridad o relación territorial que no caben en el esquema. Los principios CARE y la soberanía de datos se vuelven decisiones del ciclo ETL: qué se extrae, qué se conserva, quién valida las categorías, dónde se almacena la información y quién autoriza su uso posterior. La gobernanza debe distinguir registros públicos de conocimientos bajo protocolo comunitario y mapear las obligaciones vigentes antes de reutilizar datos territoriales (Carroll et al., 2020; Walter & Suina, 2019; Menzies, 2026; Prehn et al., 2026).",
)
replace(
    "La revisión no evaluó el flujo ETL + IA referido por el autor ni la línea de POA",
    "El artículo no verificó precisión, cobertura, accesibilidad ni errores del flujo ETL + IA; tampoco incluye evaluación con usuarios, entrevistas, actas comunitarias o mediciones de consumo energético e hídrico. Kakadu, Warddeken y Masewal aportan mecanismos y preguntas comparativas, no evidencia de resultados de IA en comunidades colombianas.",
)
remove("La soberanía de datos indígenas es una condición práctica de cualquier ampliación tecnológica.")

# Keep the conclusion concise and avoid repeating the discussion verbatim.
replace(
    "La revisión responde a la pregunta central con un mecanismo, no con una tasa de impacto:",
    "La revisión responde a la pregunta central mediante un mecanismo: la IA puede incidir cuando registros territoriales pasan por selección, normalización, búsqueda, síntesis y seguimiento. Esas operaciones pueden ampliar el acceso a información sobre un POA y también transformar qué conocimientos y autoridades quedan representados. El ONCPLI, el flujo ETL + IA que relata el autor y el trabajo sobre POA que reporta desde Munay Sune sitúan la pregunta en Colombia, pero no constituyen una evaluación de resultados comunitarios.",
)
replace(
    "La IA puede apoyar búsqueda, trazabilidad y monitoreo territorial cuando las comunidades definen la necesidad",
    "La IA puede apoyar búsqueda, trazabilidad y monitoreo cuando las comunidades definen la necesidad y conservan autoridad sobre fuentes, categorías, usos y límites. Kakadu y Warddeken ilustran posibilidades situadas de monitoreo bajo gobierno indígena; no establecen que la misma herramienta o arreglo sea apropiado para otros pueblos o para un POA colombiano. Corregir, limitar o rechazar la herramienta debe seguir siendo una opción comunitaria.",
)
replace(
    "La incidencia también tiene una dimensión material.",
    "El análisis minero-energético debe considerar también la demanda de electricidad y agua de la infraestructura de IA. Este artículo no midió esos consumos para el flujo relatado ni los atribuyó a un territorio colombiano concreto; la perspectiva técnica del autor permite formular la pregunta, pero no sustituye inventarios ni mediciones de campo (Lei et al., 2025).",
)
replace(
    "La agenda siguiente es empírica y participativa:",
    "La siguiente fase debe documentar el flujo ETL + IA —versiones, fuentes, transformaciones y errores— y acordar con las comunidades qué datos pueden incorporarse, quién los custodia y cómo se impugnan las salidas. También debe observar cambios en la representación territorial y en el seguimiento de compromisos de POA, además de medir consumos energéticos e hídricos cuando corresponda. Como este artículo no incluye trabajo de campo ni evaluación de usuarios, sus conclusiones describen mecanismos y preguntas, no efectos observados en comunidades colombianas (Carroll et al., 2020; Raji et al., 2020; Prehn et al., 2026).",
)
remove("El límite principal es que el artículo combina una revisión temática de bibliografía curada")

doc.core_properties.title = "Inteligencia artificial y cosmovisiones indígenas en Colombia"
doc.core_properties.subject = "Territorio, consulta previa y POA minero-energéticos"
doc.save(OUTPUT)
print(f"Wrote {OUTPUT}")
