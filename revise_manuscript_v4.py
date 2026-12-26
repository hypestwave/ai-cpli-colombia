from pathlib import Path
import re
import unicodedata

from docx import Document


ROOT = Path(__file__).parent
SOURCE = ROOT / "versiones" / "AI_CPLI_Colombia_v1.2_IA_territorio_consulta.docx"
OUTPUT = ROOT / "versiones" / "AI_CPLI_Colombia_v1.3_IA_cosmovision_territorio.docx"


def fold(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    return "".join(char for char in value if not unicodedata.combining(char)).casefold()


doc = Document(SOURCE)


def find(prefix: str):
    matches = [paragraph for paragraph in doc.paragraphs if fold(paragraph.text).startswith(fold(prefix))]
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


def insert_before(prefix: str, value: str, style: str = "Normal") -> None:
    find(prefix).insert_paragraph_before(value, style=style)


# Retitle the manuscript around Indigenous worldviews and territorial care.
replace(
    "INTELIGENCIA ARTIFICIAL, TERRITORIO Y CONSULTA PREVIA EN COMUNIDADES INDÍGENAS DE COLOMBIA",
    "INTELIGENCIA ARTIFICIAL Y COSMOVISIONES INDÍGENAS EN COLOMBIA: TERRITORIO, CONSULTA PREVIA Y POA MINERO-ENERGÉTICOS",
)
replace(
    "Artificial Intelligence, Territory, and Prior Consultation with Indigenous Communities in Colombia",
    "Artificial Intelligence and Indigenous Worldviews in Colombia: Territory, Prior Consultation, and Mining-Energy POAs",
)
replace("Artículo de revisión documental", "Artículo de revisión temática y reflexión situada")

replace(
    "Este artículo analiza la incidencia sociotécnica de la inteligencia artificial",
    "Este artículo pregunta cómo la inteligencia artificial (IA) puede incidir en las relaciones entre conocimiento, territorio y autoridad que sostienen cosmovisiones indígenas, y qué papel puede cumplir en la consulta previa de proyectos, obras o actividades (POA) minero-energéticos en Colombia. Sostiene que la incidencia no se limita al resultado de un modelo: ocurre cuando registros territoriales y jurídicos se seleccionan, normalizan, buscan y sintetizan para entrar en la deliberación o el seguimiento. Esas operaciones pueden ampliar el acceso a antecedentes y apoyar el cuidado territorial, o reducir relaciones vivas a categorías que una comunidad no reconoce. El artículo realiza un análisis temático de una bibliografía curada de 50 fuentes académicas con DOI, complementada por normativa, jurisprudencia, fuentes institucionales y una reflexión situada del autor. Su eje colombiano enlaza el ONCPLI público de Akubadaura; un flujo ETL con apoyo de IA que el autor reporta haber usado para estandarizar registros y disponerlos en una herramienta de apoyo comunitario; y el trabajo actual que reporta desde Fundación Munay Sune en torno a POA. El flujo se distingue de la plataforma y no se presenta como función institucional evaluada. Kakadu y Warddeken aportan experiencias comparadas de monitoreo con gobierno indígena; el caso Masewal ofrece una lente antropológica sobre cosmovisión y tecnología, no una aplicación de IA. La infraestructura de IA también tiene materialidad: su demanda de electricidad y agua depende de los centros de datos y del contexto. El análisis no mide impactos comunitarios en Colombia ni el consumo del flujo descrito; concluye que cualquier apoyo requiere control comunitario de fuentes, categorías, usos y posibilidad de corregir o rechazar resultados.",
)
replace(
    "La incidencia de la IA no depende solo de su precisión.",
    "El argumento central es que una misma mediación puede volver consultable la información sobre un territorio y, a la vez, reducir relaciones de conocimiento y autoridad a categorías externas. Los casos comparados muestran posibilidades de cuidado bajo liderazgo indígena; no demuestran resultados para Colombia. El flujo ETL + IA que el autor relata, el ONCPLI público y el trabajo que reporta desde Munay Sune permiten formular una pregunta situada sobre la relación entre información, consulta previa y POA. El autor presenta su experiencia como reflexión técnica, no como evaluación independiente ni como evidencia de efectos percibidos por comunidades. La infraestructura que hace posible la IA también demanda electricidad y agua, aspecto relevante para un análisis minero-energético que este artículo plantea como dimensión de investigación y no como huella ya medida.",
)
replace(
    "Palabras clave: inteligencia artificial;",
    "Palabras clave: inteligencia artificial; pueblos indígenas; cosmovisiones; antropología de la tecnología; territorio; cuidado territorial; consulta previa; proyectos, obras o actividades; ONCPLI; ETL; soberanía de datos; gobernanza minero-energética.",
)
replace(
    "This article examines the sociotechnical effects of artificial intelligence",
    "This article asks how artificial intelligence (AI) may affect the relations among knowledge, territory, and authority that sustain Indigenous worldviews, and what role it may play in prior consultation concerning mining-energy projects, works, and activities (POAs) in Colombia. It argues that AI's effects do not reside only in a model's output: they arise as territorial and legal records are selected, normalized, searched, and summarized for deliberation or follow-up. These operations may widen access to records and support territorial care, or reduce living relations to categories a community does not recognize. The article offers a thematic analysis of a curated bibliography of 50 academic sources with DOIs, complemented by legislation, case law, institutional materials, and a situated reflection by the author. Its Colombian thread links Akubadaura's public ONCPLI; an ETL workflow with AI assistance that the author reports using to standardize records and make them available through a community-support tool; and the author's current account of Fundación Munay Sune work concerning POAs. The workflow is distinguished from the public platform and is not presented as an evaluated institutional feature. Kakadu and Warddeken provide comparative examples of Indigenous-governed monitoring; the Masewal case offers an anthropological lens on cosmovision and technology, not an AI deployment. AI infrastructure also has material demands: electricity and water use depend on data centers and local conditions. The article does not measure community outcomes in Colombia or the footprint of the reported workflow. It concludes that support tools require community authority over sources, categories, uses, and the right to correct or refuse outputs.",
)
replace(
    "AI’s effects depend on more than predictive or retrieval accuracy.",
    "The central argument is that the same mediation can make information about a territory searchable while reducing relations of knowledge and authority to external categories. Comparative cases show possibilities for territorial care under Indigenous leadership; they do not establish outcomes in Colombia. The author's account of an ETL-plus-AI workflow, the public ONCPLI, and reported Munay Sune work create a situated question about information, prior consultation, and POAs. The author presents this experience as technical reflection, not an independent evaluation or evidence of community-perceived effects. AI infrastructure also requires electricity and water, a relevant dimension for mining-energy analysis that this article identifies as a research question rather than a measured footprint.",
)
replace(
    "Keywords: artificial intelligence;",
    "Keywords: artificial intelligence; Indigenous Peoples; worldviews; anthropology of technology; territory; territorial care; prior consultation; projects, works and activities; ONCPLI; ETL; Indigenous data sovereignty; mining-energy governance.",
)

# Make the local case and the thesis the bridge between law, information, and AI.
insert_before(
    "El artículo tiene cuatro objetivos:",
    "La trayectoria que ordena el análisis es situada. El ONCPLI de Akubadaura ofrece una infraestructura pública para consultar información jurídica; por separado, el autor reporta haber usado un flujo ETL con apoyo de IA para estandarizar registros y disponerlos en una herramienta de apoyo a comunidades. También reporta trabajo actual desde Fundación Munay Sune en torno a POA minero-energéticos. El paso entre estos momentos permite estudiar cómo la información pasa de registros jurídicos a herramientas de apoyo y, después, a preguntas sobre decisiones que afectan territorios. Las páginas institucionales documentan el Observatorio y la participación de la Fundación en iniciativas de tecnología jurídica, pero no describen el flujo ETL + IA ni la línea actual de POA; esos dos elementos se atribuyen al relato del autor y no se presentan como resultados evaluados (Comunidad de Juristas Akubadaura, s. f.; Fundación Munay Sune, 2026).",
)
insert_before(
    "El artículo tiene cuatro objetivos:",
    "La pregunta que guía el trabajo es: ¿por medio de qué operaciones informacionales puede incidir la IA en las relaciones que sostienen una cosmovisión territorial, y bajo qué condiciones puede apoyar la participación en procesos de consulta previa sobre POA? La proposición analítica es que esa incidencia aparece en decisiones encadenadas de selección, normalización, búsqueda, síntesis y seguimiento. Cada paso puede ampliar la capacidad de examinar información o estrechar qué conocimientos y autoridades resultan visibles. Esta proposición organiza la revisión; no equivale a una medición de impacto en comunidades colombianas.",
)

# State the actual scope of the documentary method without implying a systematic review.
replace(
    "Se realizó una revisión documental estructurada con análisis temático.",
    "Se realizó un análisis temático de una bibliografía curada, complementada por normativa, jurisprudencia y fuentes institucionales. El corpus final incorpora 50 publicaciones académicas con DOI. La experiencia técnica del autor en tecnología jurídica y energía se incorpora como reflexión situada, separada del análisis documental; no se codifica como entrevista, etnografía ni evaluación de resultados comunitarios. Como la biblioteca de trabajo no conserva una bitácora completa de identificación, deduplicación, cribado y exclusión, el diseño no se presenta como revisión sistemática PRISMA 2020 ni como corpus exhaustivo (Braun & Clarke, 2006; Page et al., 2021).",
)
replace(
    "La bibliografía final conserva 50 referencias con DOI.",
    "Se partió de la bibliografía y los documentos ya reunidos en la carpeta del proyecto, y se amplió con búsquedas dirigidas sobre IA indígena, cosmovisión, soberanía de datos, monitoreo territorial y consulta minera colombiana. Para las nuevas fuentes se cotejaron DOI y metadatos con páginas editoriales, Crossref o repositorios institucionales. El corpus reúne investigación empírica, análisis conceptuales y un comentario antropológico de Menzies; no se atribuye el mismo peso metodológico a esos géneros. La búsqueda inicial no conserva una bitácora suficiente para reconstruir bases, consultas y decisiones de cribado, por lo que la selección se declara curada y no exhaustiva.",
)
replace(
    "Las fuentes se agruparon en cinco categorías:",
    "Las fuentes se agruparon en seis categorías: (a) consulta previa, política minera y obligaciones relacionadas con POA; (b) flujos documentales, ETL y usos de IA para búsqueda, síntesis o monitoreo; (c) autoridad sobre datos y protocolos comunitarios; (d) cosmovisión, relaciones con el territorio y traducción digital de conocimientos; (e) evidencia de casos indígenas y límites de su comparación con Colombia; y (f) materialidad energética e hídrica de la infraestructura digital. El análisis es documental y reflexivo: no estima efectos de IA ni generaliza experiencias de un pueblo a otro.",
)
replace("2.6 Inferencia temática desde la bibliografía DOI curada", "2.6 Ejes de lectura y proposición analítica")
replace(
    "La síntesis conecta cinco planos.",
    "El análisis sigue una cadena de mediaciones: relaciones territoriales y POA; registros jurídicos, ambientales e institucionales; extracción y normalización mediante ETL; búsqueda y síntesis asistidas por IA; y uso de la información en deliberación y seguimiento. La incidencia se interpreta en tres dimensiones conectadas: epistemológica y cosmológica —qué relaciones y conocimientos se vuelven legibles—; política y organizativa —quién define categorías, valida resultados y conserva autoridad—; y material-territorial —qué prácticas de cuidado, infraestructura y decisiones energéticas se apoyan o se alteran—. La tesis es que una mayor legibilidad documental puede ampliar acceso y coordinación, pero no garantiza que la representación preserve relaciones, protocolos o diferencias entre pueblos. La literatura comparada ayuda a identificar mecanismos y condiciones; no mide resultados del flujo colombiano.",
)
replace(
    "El autor es ingeniero electromecánico, tiene formación en energías renovables",
    "El autor es ingeniero electromecánico, tiene formación en energías renovables y está vinculado al Grupo de Investigación y Desarrollo en Energías (GRIDEN) de la Universidad Francisco de Paula Santander. Su trayectoria y experiencias profesionales en el sector minero-energético orientan la atención hacia infraestructura, energía, agua y flujos de datos; no sustituyen la interpretación de las autoridades ni de los pueblos indígenas. La experiencia del autor con el ONCPLI y el flujo ETL + IA se usa como caso reflexivo de tecnología jurídica, y el trabajo que reporta desde Fundación Munay Sune sobre POA se registra como contexto de una línea en desarrollo. Como no se dispone de bitácoras, especificaciones técnicas, evaluación de errores, entrevistas ni actas comunitarias, el artículo no atribuye a esos procesos resultados sociales observados.",
)

# Bring the energy-water materiality of AI into the mining-energy argument.
insert_before(
    "3.3 Arquitecturas de inteligencia artificial para la integración de información institucional",
    "La relación con el sector minero-energético tiene dos direcciones. La IA puede apoyar la organización de información usada en consultas sobre POA, pero la infraestructura digital que permite procesarla también demanda electricidad y agua. El uso de agua por carga de trabajo en centros de datos depende de eficiencia de servidores, electricidad, utilización, refrigeración e infraestructura; no existe una cifra única que pueda trasladarse sin más de un sitio a otro (Lei et al., 2025). Por eso, el artículo distingue entre los posibles efectos de una herramienta sobre la información de un POA y la huella material de la infraestructura que la ejecuta. No se estima el consumo del flujo relatado por el autor ni se atribuye un impacto hídrico o energético a comunidades colombianas concretas.",
)
insert_before(
    "3.2 Información, poder y gobernanza en proyectos minero-energéticos",
    "El análisis distingue la regla jurídica de su puesta en práctica. La etnografía de políticas públicas muestra que los objetivos institucionales adquieren sentido en rutinas, traducciones y relaciones concretas; aquí ese enfoque ayuda a preguntar quién prepara los registros, qué se vuelve visible en un expediente y cómo la herramienta entra en la deliberación. No constituye evidencia sobre la implementación de una consulta colombiana específica, que requeriría observación y voces de sus participantes (Mosse, 2004).",
)
insert_before(
    "3.3 Arquitecturas de inteligencia artificial para la integración de información institucional",
    "La licencia social para operar permite analizar expectativas, confianza y legitimidad en el sector minero, pero no equivale al derecho a la consulta previa ni reemplaza obligaciones estatales o el consentimiento cuando sea jurídicamente exigible. La literatura sobre bienes comunes aporta preguntas sobre reglas colectivas, rendición de cuentas y capacidad de decisión; sus modelos no deben imponerse como plantilla universal ni desplazar las instituciones propias de cada pueblo (Prno & Slocombe, 2012; Ostrom, 1990).",
)
insert_before(
    "En teoría, los modelos supervisados podrían estimar patrones administrativos",
    "Cuando la búsqueda o la síntesis se apoyan en modelos fundacionales, la herramienta hereda límites de sus datos de entrenamiento, su escala y sus decisiones de diseño; su amplitud para realizar tareas distintas no los vuelve neutrales ni adecuados para todos los contextos (Bommasani et al., 2021). La opacidad dificulta reconstruir por qué un sistema produce una clasificación, y las abstracciones técnicas pueden ocultar cómo se distribuyen errores y daños entre grupos (Burrell, 2016; Selbst et al., 2019). La literatura sobre sesgo y justicia algorítmica documenta que el desempeño desigual y las categorías de diseño pueden reproducir exclusiones; por eso, una síntesis que parezca coherente no debe tratarse como representación completa de una cosmovisión ni como evidencia suficiente para decidir sobre un POA (Crawford & Calo, 2016; Mehrabi et al., 2021; Zou & Schiebinger, 2018).",
)
insert_before(
    "Desde esta perspectiva, la incidencia cultural y antropológica de la IA debe estudiarse en cada fase:",
    "La investigación sobre conocimientos indígenas y ambiente muestra por qué el contexto importa: agricultores quechuas interpretan cambios climáticos desde prácticas y relaciones locales; los análisis de evaluaciones climáticas examinan qué ocurre al incluir conocimiento indígena en marcos científicos; y la crítica indígena del Antropoceno cuestiona relatos universales de crisis que omiten historias coloniales y futuros propios (Boillat & Berkes, 2013; Ford et al., 2016; Whyte, 2018). Los debates sobre conservación también advierten que una política territorial puede proteger ecosistemas y, al mismo tiempo, restringir derechos si excluye a sus custodios (Colchester, 2004). Estas fuentes ayudan a formular preguntas antropológicas sobre representación y cuidado; no estudian despliegues de IA ni autorizan a extrapolar una experiencia a todos los pueblos.",
)

replace(
    "3.5 Cosmovisión indígena y epistemologías del Sur",
    "3.5 Cosmovisiones indígenas, relaciones territoriales e incidencia de la IA",
)
insert_before(
    "3.5 Cosmovisiones indígenas, relaciones territoriales e incidencia de la IA",
    "La soberanía de datos indígenas convierte la participación en autoridad sobre creación, acceso, interpretación, almacenamiento y reutilización de la información; no basta con consultar a las comunidades después de fijar el sistema. Los debates sobre datos abiertos muestran que la disponibilidad pública tampoco elimina las obligaciones de gobierno colectivo (Rainie et al., 2019). Los marcos de innovación responsable añaden preguntas de anticipación, reflexión, inclusión y respuesta; su utilidad depende de que la inclusión signifique autoridad efectiva y posibilidad de detener o cambiar un uso (Stilgoe et al., 2013).",
)
replace(
    "No existe una cosmovisión indígena única que pueda traducirse a una taxonomía de IA.",
    "En este artículo, cosmovisión nombra formas situadas de relacionar territorio, personas, seres no humanos, memoria, autoridad, prácticas materiales y conocimiento; no se usa como una doctrina uniforme ni como una lista de creencias que pueda codificarse de una vez. La IA no modifica por sí sola una cosmovisión: puede mediarla cuando selecciona qué saberes se registran, convierte relaciones en categorías, produce síntesis que circulan como representación autorizada o vincula datos con decisiones. El estudio Masewal analiza tecnologías comunitarias y propone lentes micro, meso y macro para pensar prácticas cotidianas, autonomía colectiva y relaciones ecológicas; no estudia un despliegue de IA y sus conceptos no se trasladan como molde a otros pueblos (Guerrero Millan et al., 2024). La reflexión de Menzies, desde una tradición Gitxaała concreta, subraya que los conocimientos y relatos se rigen por protocolos y autoridad; no representa a todos los pueblos indígenas (Menzies, 2026).",
)
replace(
    "Desde esta perspectiva, la incidencia cultural y antropológica de la IA debe estudiarse en cada fase:",
    "Desde esta perspectiva, la incidencia cultural y antropológica de la IA debe estudiarse en cada fase: qué conocimientos se registran; cuáles quedan fuera por ser orales, relacionales o reservados; qué categorías se imponen al normalizarlos; quién puede interpretar una síntesis; y qué autoridad conserva cada comunidad para restringir, corregir o retirar información. Una representación digital puede apoyar memoria y coordinación, pero no equivale al conocimiento vivo ni a las relaciones que lo sostienen. Estas preguntas enlazan los enfoques decoloniales con reglas concretas de diseño y gobernanza (Escobar, 2015; Quijano, 2000; Tuhiwai Smith, 2021; Prehn et al., 2026).",
)

replace("4. RESULTADOS", "4. HALLAZGOS DOCUMENTALES Y CASO SITUADO")
replace(
    "En la etapa de extracción, el valor no está solo en reunir registros:",
    "En la etapa de extracción, el valor no está solo en reunir registros: cada elemento debe conservar entidad emisora, enlace, fecha, versión, ámbito territorial y documento de origen. El registro público no representa por sí solo todo el conocimiento sobre un territorio, y la falta de un dato en una base no demuestra que no exista una afectación. La herramienta debe distinguir documentos institucionales de conocimientos comunitarios, que no se incorporan por defecto ni se consideran abiertos por el solo hecho de referirse a un POA. La trazabilidad permite volver a la fuente, corregir un dato y reconocer vacíos de cobertura (Lewis et al., 2020; Gebru et al., 2021).",
)
replace(
    "4.5 ONCPLI, Fundación Munay Sune y POA: continuidad de la experiencia",
    "4.5 Continuidad del caso colombiano: ONCPLI, Munay Sune y POA",
)

# Rebuild the discussion around the causal chain, the author's position, and the limits.
replace(
    "El recorrido del artículo parte del POA que puede transformar un territorio,",
    "La revisión sostiene una proposición sobre el mecanismo de incidencia: la información pasa primero por una traducción del territorio a registros jurídicos y administrativos, y luego por otra traducción de esos registros a búsquedas, síntesis o alertas que pueden llegar a la consulta y al seguimiento de un POA. La IA opera en esta segunda mediación, pero hereda decisiones de la primera. Por eso el mismo flujo puede hacer más localizable un expediente y a la vez estrechar qué relaciones territoriales aparecen en él. En el caso situado, el ONCPLI es la infraestructura pública, el ETL + IA es una experiencia técnica que el autor reporta aparte, y Munay Sune conecta el relato con POA minero-energéticos; este encadenamiento organiza preguntas de investigación, no prueba impactos comunitarios.",
)
replace(
    "La posición profesional del autor aporta conocimiento sobre infraestructura, energía y procesamiento de registros,",
    "La posición del autor permite observar un aspecto que una lectura centrada solo en el modelo puede pasar por alto: la infraestructura energética que sostiene el procesamiento. La literatura sobre centros de datos muestra que el uso de agua por carga depende de la eficiencia, la fuente de electricidad, la refrigeración y el contexto local (Lei et al., 2025). Esta referencia técnica ayuda a vincular IA, energía y territorio, pero no permite estimar la huella del flujo ETL + IA relatado. El artículo plantea así dos preguntas distintas: qué hace la herramienta con la información sobre un POA y qué recursos exige la infraestructura que la ejecuta.",
)
replace(
    "La antropología de la IA permite describir la incidencia con más precisión que una oposición entre adopción y rechazo.",
    "La trayectoria profesional del autor —ingeniería electromecánica, formación en energías renovables y pertenencia a GRIDEN— aporta un lugar de observación sobre infraestructura y decisiones minero-energéticas. No acredita por sí misma qué efectos experimentan las comunidades ni cómo interpretan una herramienta. La autoridad para valorar pertinencia, protocolos y daños corresponde a cada pueblo y sus instancias; una investigación siguiente necesita diálogo y evaluación directa bajo reglas acordadas, no reemplazar trabajo antropológico con experiencia técnica (Fals Borda, 1987; Tuhiwai Smith, 2021).",
)
replace(
    "La experiencia comparada muestra que el cuidado del territorio no se obtiene añadiendo datos indígenas",
    "La antropología de la IA permite describir la incidencia en escalas relacionadas. En la vida cotidiana, una búsqueda, mapa o resumen puede cambiar quién encuentra información y cuánto tiempo requiere. En la escala comunitaria, la normalización puede facilitar coordinación o alterar protocolos sobre quién habla y qué puede circular. En la escala territorial, sensores y análisis pueden apoyar monitoreo ecológico, pero también introducir vigilancia, dependencia o exposición de lugares sensibles. Los lentes micro, meso y macro del estudio Masewal sirven para formular preguntas, no para trasladar una sola cosmovisión a todos los pueblos (Guerrero Millan et al., 2024; Menzies, 2026; Robinson et al., 2022; Penton et al., 2026).",
)
replace(
    "La tensión central es concreta: al normalizar datos, una herramienta puede hacer que un expediente complejo",
    "Los casos de Kakadu y Warddeken muestran que el cuidado territorial no se obtiene añadiendo datos indígenas a un modelo ya cerrado. En Kakadu, propietarios tradicionales participaron en la selección e interpretación de evidencias para el manejo de Nardab; en Warddeken, la IA se negocia dentro de metas de monitoreo y gobierno comunitario. Estos casos ayudan a identificar condiciones de coproducción y control, pero no permiten inferir que un diseño equivalente sea apropiado para un pueblo colombiano o para cualquier POA (Robinson et al., 2022; Penton et al., 2026).",
)
replace(
    "La revisión no evaluó el flujo ETL + IA referido por el autor",
    "La tensión central es concreta: al normalizar datos, una herramienta puede hacer que un expediente complejo sea más fácil de buscar y, en el mismo paso, borrar diferencias de lengua, autoridad o relación territorial que no caben en el esquema. El beneficio de ordenar información y el riesgo de simplificarla nacen de la misma transformación. Los principios CARE y la soberanía de datos deben traducirse en decisiones del ciclo ETL: qué se extrae, qué se conserva, quién valida categorías, dónde se almacena y quién autoriza cada uso posterior (Carroll et al., 2020; Prehn et al., 2026).",
)
replace(
    "La soberanía de datos indígenas es una condición práctica de cualquier ampliación tecnológica.",
    "La revisión no evaluó el flujo ETL + IA referido por el autor ni la línea de POA que reporta Fundación Munay Sune. No contó con pruebas de precisión, comparación con expedientes originales, evaluación de accesibilidad, entrevistas con usuarios, actas comunitarias ni mediciones energéticas o hídricas del sistema. Los casos australianos y el estudio Masewal se usan para contrastar posibilidades y preguntas de gobernanza, no para inferir eficacia en Colombia. Esta delimitación separa las fuentes publicadas de la experiencia profesional del autor.",
)
replace(
    "Los casos comparados impiden presentar la IA únicamente como amenaza o como solución.",
    "La soberanía de datos indígenas es una condición práctica de cualquier ampliación tecnológica. La protección no se limita a nombres o datos personales: incluye autoridad sobre historias, conocimientos, cartografía, imágenes, relaciones ecológicas y criterios de clasificación. El artículo no afirma que el marco colombiano carezca de regulación aplicable; sostiene que una herramienta debe mapear las obligaciones vigentes y acordar gobernanza colectiva antes de reutilizar datos territoriales (Carroll et al., 2020; Walter & Suina, 2019; Menzies, 2026; Prehn et al., 2026).",
)
# State the conclusion directly and keep the empirical limits visible.
replace(
    "La revisión conecta la incidencia de la IA con el territorio, la consulta previa",
    "La revisión responde a la pregunta central con un mecanismo, no con una tasa de impacto: la IA puede incidir cuando los registros territoriales pasan por selección, normalización, búsqueda, síntesis y seguimiento. En ese trayecto puede ampliar acceso a información sobre un POA y también transformar qué conocimientos y autoridades quedan representados. El ONCPLI, el flujo ETL + IA que el autor relata y el trabajo que reporta desde Munay Sune sitúan la pregunta en una continuidad colombiana, pero no constituyen una evaluación independiente de resultados comunitarios.",
)
replace(
    "La IA puede apoyar búsqueda, trazabilidad y monitoreo territorial",
    "La IA puede apoyar búsqueda, trazabilidad y monitoreo territorial cuando las comunidades definen la necesidad y conservan autoridad sobre fuentes, categorías, usos y límites. Kakadu y Warddeken muestran posibilidades situadas de integrar IA, conocimiento ecológico y cuidado territorial bajo gobierno indígena; no prueban que ese diseño sea apropiado para cada pueblo o POA colombiano. Las comunidades deben poder corregir, limitar o rechazar la herramienta.",
)
replace(
    "La agenda siguiente es empírica y participativa:",
    "La incidencia también tiene una dimensión material. La electricidad y el agua asociadas a centros de datos dependen de eficiencia, refrigeración, utilización y condiciones locales; el artículo no midió esos consumos para la herramienta relatada ni los atribuyó a un territorio colombiano concreto. La formación electromecánica del autor y su vínculo con GRIDEN permiten formular esta pregunta sectorial, pero no sustituyen inventarios ni evaluaciones de campo (Lei et al., 2025).",
)
replace(
    "La investigación futura debe realizarse con pueblos y autoridades concretas,",
    "La agenda siguiente es empírica y participativa: documentar el flujo ETL + IA con versiones, fuentes, transformaciones y errores; acordar con las comunidades qué datos pueden incorporarse; probar comprensión, accesibilidad y posibilidad de impugnación; y observar cómo cambian la representación de relaciones territoriales y el seguimiento de compromisos de POA. También debe medir la demanda de energía y agua cuando corresponda, y acordar custodia, acceso, rectificación, usos secundarios y beneficios antes de reutilizar datos (Carroll et al., 2020; Raji et al., 2020; Prehn et al., 2026).",
)
replace(
    "El límite principal de este artículo es que combina una revisión documental con una reflexión profesional del autor,",
    "El límite principal es que el artículo combina una revisión temática de bibliografía curada con reflexión profesional, pero no incluye trabajo de campo ni evaluación de usuarios. Una siguiente fase debe documentar el flujo, revisar sus categorías con autoridades y métodos acordados con los pueblos participantes, y medir efectos y costos materiales en un caso concreto. Hasta entonces, las incidencias descritas son mecanismos y preguntas sustentados en literatura comparada, no resultados observados en comunidades colombianas.",
)

# Remove the editorial planning table; its useful questions are now integrated in prose.
for table in list(doc.tables):
    table._element.getparent().remove(table._element)

# Correct and alphabetize the complete author-date reference list.
references_heading = find("REFERENCIAS")
paragraphs = doc.paragraphs
heading_index = next(i for i, paragraph in enumerate(paragraphs) if paragraph._element is references_heading._element)
entries = [paragraph for paragraph in paragraphs[heading_index + 1:] if re.match(r"^\d+\.\s+", paragraph.text.strip())]
doi_entries = [paragraph.text.strip() for paragraph in entries if re.search(r"https?://doi\.org/", paragraph.text, re.I)]
institutional_entries = [paragraph.text.strip() for paragraph in entries if not re.search(r"https?://doi\.org/", paragraph.text, re.I)]
doi_entries = [re.sub(r"^\d+\.\s+", "", item) for item in doi_entries]
institutional_entries = [re.sub(r"^\d+\.\s+", "", item) for item in institutional_entries]

doi_entries = [item for item in doi_entries if not item.startswith("Moher, D., et al. (2009).")]

reference_updates = {
    "10.1145/3613904.3642598": "Guerrero Millan, C., Nissen, B., & Pschetz, L. (2024). Cosmovision of data: An indigenous approach to technologies for self-determination. In Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems (pp. 1–13, Article 617). Association for Computing Machinery. https://doi.org/10.1145/3613904.3642598",
    "10.1111/csp2.70331": "Penton, C. E., Macdonald, J. M., Nabulwad, S., Nabulwad, T., Nabarlambarl, R., Nabarlambarl-Billis, S., Guymala, A., Guymala, A., Guymala, A., Nabulwad, A., Namarnyilk, M., Smith, E., Ernst, C., Mason, E.-M., Stevens, A., Nabarlambarl, D., & Robinson, C. J. (2026). Reimagining artificial intelligence applications for Indigenous-led community-based wildlife monitoring: Insights from biodiversity surveys in the Warddeken Indigenous protected area in northern Australia. Conservation Science and Practice, 8(7), e70331. https://doi.org/10.1111/csp2.70331",
    "10.5751/ES-13747-270436": "Robinson, C. J., Macdonald, J. M., Perry, J., Bangalang, N.-G., Nayinggul, A., Nadji, J., Nayinggul, A., Dempsey, S., Nadji, S., McCartney, S., Taylor, A., Hunter, F., May, K., Cooper, D., Moyle, F., Drummond, A., Borovac, C., van Bodegraven, S., Gilfedder, M., … Douglas, M. M. (2022). Coproduction mechanisms to weave Indigenous knowledge, artificial intelligence, and technical data to enable Indigenous-led adaptive decision making: Lessons from Australia’s joint managed Kakadu National Park. Ecology and Society, 27(4), 36. https://doi.org/10.5751/ES-13747-270436",
}

reference_updates.update({
    "10.1111/j.1467-7660.2008.00517.x": "Bebbington, A., Hinojosa, L., Humphreys Bebbington, D., Burneo, M. L., & Warnaars, X. (2008). Contention and ambiguity: Mining and the possibilities of development. Development and Change, 39(6), 887–914. https://doi.org/10.1111/j.1467-7660.2008.00517.x",
    "10.1145/3442188.3445922": "Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (pp. 610–623). Association for Computing Machinery. https://doi.org/10.1145/3442188.3445922",
    "10.48550/arXiv.2108.07258": "Bommasani, R., Hudson, D. A., Adeli, E., Altman, R., Arora, S., von Arx, S., Bernstein, M. S., Bohg, J., Bosselut, A., Brunskill, E., Brynjolfsson, E., Buch, S., Card, D., Castellon, R., Chatterji, N., Chen, A., Creel, K., Davis, J. Q., Demszky, D., … Liang, P. (2021). On the opportunities and risks of foundation models [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2108.07258",
    "10.5334/dsj-2020-043": "Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovett, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. Data Science Journal, 19(1), 43. https://doi.org/10.5334/dsj-2020-043",
    "10.1007/s11023-018-9482-5": "Floridi, L., Cowls, J., Beltrametti, M., Chatila, R., Chazerand, P., Dignum, V., Luetge, C., Madelin, R., Pagallo, U., Rossi, F., Schafer, B., Valcke, P., & Vayena, E. (2018). AI4People: An ethical framework for a good AI society: Opportunities, risks, principles, and recommendations. Minds and Machines, 28, 689–707. https://doi.org/10.1007/s11023-018-9482-5",
    "10.1038/nclimate2954": "Ford, J. D., Cameron, L., Rubis, J., Maillet, M., Nakashima, D., Cunsolo Willox, A., & Pearce, T. (2016). Including Indigenous knowledge and experience in IPCC assessment reports. Nature Climate Change, 6, 349–353. https://doi.org/10.1038/nclimate2954",
    "10.1073/pnas.1405135111": "Franks, D. M., Davis, R., Bebbington, A. J., Ali, S. H., Kemp, D., & Scurrah, M. (2014). Conflict translates environmental and social risk into business costs. Proceedings of the National Academy of Sciences, 111(21), 7576–7581. https://doi.org/10.1073/pnas.1405135111",
    "10.1145/3458723": "Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. Communications of the ACM, 64(12), 86–92. https://doi.org/10.1145/3458723",
    "10.48550/arXiv.2005.11401": "Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. Advances in Neural Information Processing Systems, 33, 9459–9474. https://doi.org/10.48550/arXiv.2005.11401",
    "10.1145/3457607": "Mehrabi, N., Morstatter, F., Saxena, N., Lerman, K., & Galstyan, A. (2021). A survey on bias and fairness in machine learning. ACM Computing Surveys, 54(6), 115:1–115:35. https://doi.org/10.1145/3457607",
    "10.1145/3287560.3287596": "Mitchell, M., Wu, S., Zaldivar, A., Barnes, P., Vasserman, L., Hutchinson, B., Spitzer, E., Raji, I. D., & Gebru, T. (2019). Model cards for model reporting. In Proceedings of the Conference on Fairness, Accountability, and Transparency (pp. 220–229). Association for Computing Machinery. https://doi.org/10.1145/3287560.3287596",
    "10.1136/bmj.n71": "Page, M. J., McKenzie, J. E., Bossuyt, P. M., Boutron, I., Hoffmann, T. C., Mulrow, C. D., Shamseer, L., Tetzlaff, J. M., Akl, E. A., Brennan, S. E., Chou, R., Glanville, J., Grimshaw, J. M., Hróbjartsson, A., Lalu, M. M., Li, T., Loder, E. W., Mayo-Wilson, E., McDonald, S., … Moher, D. (2021). The PRISMA 2020 statement: An updated guideline for reporting systematic reviews. BMJ, 372, n71. https://doi.org/10.1136/bmj.n71",
    "10.47622/9781928331957": "Rainie, S. C., Kukutai, T., Walter, M., Figueroa-Rodríguez, O. L., Walker, J., & Axelsson, P. (2019). Issues in open data: Indigenous data sovereignty. In T. Davies, S. Walker, M. Rubinstein, & F. Perini (Eds.), The state of open data: Histories and horizons (pp. 300–319). African Minds; International Development Research Centre. https://doi.org/10.47622/9781928331957",
    "10.1145/3351095.3372873": "Raji, I. D., Smart, A., White, R. N., Mitchell, M., Gebru, T., Hutchinson, B., Smith-Loud, J., Theron, D., & Barnes, P. (2020). Closing the AI accountability gap: Defining an end-to-end framework for internal algorithmic auditing. In Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency (pp. 33–44). Association for Computing Machinery. https://doi.org/10.1145/3351095.3372873",
    "10.1145/3287560.3287598": "Selbst, A. D., Boyd, D., Friedler, S. A., Venkatasubramanian, S., & Vertesi, J. (2019). Fairness and abstraction in sociotechnical systems. In Proceedings of the Conference on Fairness, Accountability, and Transparency (pp. 59–68). Association for Computing Machinery. https://doi.org/10.1145/3287560.3287598",
})

updated_entries = []
for item in doi_entries:
    doi_match = re.search(r"https?://doi\.org/(\S+)", item, re.I)
    doi = doi_match.group(1).rstrip(".,)") if doi_match else ""
    updated_entries.append(reference_updates.get(doi, item))

updated_entries.append(
    "Lei, N., Lu, J., Shehabi, A., & Masanet, E. R. (2025). The water use of data center workloads: A review and assessment of key determinants. Resources, Conservation and Recycling, 219, 108310. https://doi.org/10.1016/j.resconrec.2025.108310"
)

if len(updated_entries) != 50:
    raise ValueError(f"Expected 50 DOI references after update, found {len(updated_entries)}")
if len(institutional_entries) != 10:
    raise ValueError(f"Expected 10 institutional/legal references, found {len(institutional_entries)}")

for paragraph in entries:
    paragraph._element.getparent().remove(paragraph._element)

intro = find("La bibliografía reúne 50 referencias")
intro.runs[0].text = "La bibliografía reúne 50 publicaciones académicas con DOI y fuentes normativas, jurisprudenciales e institucionales identificadas mediante sus URL oficiales."
for run in intro.runs[1:]:
    run.text = ""

for item in sorted(updated_entries + institutional_entries, key=str.casefold):
    doc.add_paragraph(item, style="Normal")

doc.core_properties.title = "Inteligencia artificial y cosmovisiones indígenas en Colombia"
doc.core_properties.subject = "Territorio, consulta previa y POA minero-energéticos"
doc.save(OUTPUT)
print(f"Wrote {OUTPUT}")
print(f"DOI references: {len(updated_entries)}; institutional/legal sources without DOI: {len(institutional_entries)}")
