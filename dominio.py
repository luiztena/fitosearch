# dominio.py
# Lista de vocabulário técnico de fitopatologia (PT/EN) para filtro de relevância.
# Critério: termos específicos o suficiente para não aparecerem com frequência
# em medicina humana/veterinária, engenharia, geologia ou outras áreas não relacionadas.
#
# ATENÇÃO: Esta lista é usada com match por radical/prefixo (tamanho 6).
# Palavras que geram radicais genéricos foram removidas dos unitários
# e mantidas apenas em formas compostas (frases exatas).

PALAVRAS_DOMINIO = [
    # ============================================================
    # -- Agentes causais e grupos taxonômicos --
    # ============================================================
    # Unitários seguros (radical >= 6 não colide com palavras comuns)
    "fungo", "fungos", "fungus", "fungi", "fungal", "fúngico",
    "fitovírus", "phytovirus",
    "nematoide", "nematoides", "nematode", "nematodes",
    "oomiceto", "oomicetes", "oomycete", "oomycetes",
    "viroide", "viroids", "viroid",
    "patógeno", "patógenos", "pathogen", "pathogens",
    "fitopatógeno", "phytopathogen",
    "fitoplasma", "phytoplasma", "fitoplasmas", "phytoplasmas",
    "actinomiceto", "actinomycete",
    "riquétsia", "rickettsia",
    "ácaro", "acaro", "ácaros",

    # Removidos dos unitários (genéricos demais): bactéria, bacteria, bacterial,
    # vírus, virus, viral, microrganismo, microorganism, espiroplasma, protozoário

    # ============================================================
    # -- Doença e patologia --
    # ============================================================
    "fitopatologia", "phytopathology", "fitopatológico", "phytopathological",
    "patogênese", "pathogenesis", "patogenicidade", "pathogenicity",
    "inóculo", "inoculum", "inóculos", "inocula",
    "virulência", "virulence", "virulento", "virulent",
    "infectividade", "infectivity",
    "epifitia", "epiphytotic", "epifitiologia", "epiphytiology",
    "patologia de sementes", "seed pathology",
    "complexo de doenças", "disease complex",
    "morte súbita", "sudden death", "morte descendente", "dieback",

    # Removidos: infecção, infection, infecções, infections, infectar, infect,
    # epidemiologia, epidemiology, epidemia, epidemic, doença de planta, plant disease,
    # doenças de plantas, plant diseases (substituídos por compostos abaixo)

    # Compostos para conceitos genéricos (só passam se a frase exata aparecer)
    "doença de planta", "plant disease", "doenças de plantas", "plant diseases",
    "doença radicular", "root disease",
    "doença foliar", "foliar disease", "leaf disease",
    "doença de solo", "soilborne disease", "soil-borne disease",
    "doença pós-colheita", "postharvest disease", "post-harvest disease",
    "infecção fúngica", "fungal infection",
    "infecção bacteriana", "bacterial infection",
    "patógeno de solo", "soilborne pathogen", "soil-borne pathogen",
    "patógeno foliar", "foliar pathogen",
    "patógeno radicular", "root pathogen",
    "patógeno vascular", "vascular pathogen",
    "patógeno de sementes", "seedborne pathogen", "seed-borne pathogen",

    # ============================================================
    # -- Sintomas e sinais específicos --
    # ============================================================
    "necrose", "necrosis", "necrótico", "necrotic",
    "necrose foliar", "leaf necrosis",
    "clorose", "chlorosis", "clorótico", "chlorotic",
    "murcha", "wilt",
    "murcha bacteriana", "bacterial wilt",
    "murcha de fusarium", "fusarium wilt",
    "murcha de verticillium", "verticillium wilt",
    "cancro", "canker", "cancro bacteriano", "bacterial canker",
    "cancro cítrico", "citrus canker",
    "podridão", "podridão radicular", "root rot",
    "podridão do colo", "crown rot", "podridão de fruto", "fruit rot",
    "podridão mole", "soft rot", "podridão seca", "dry rot",
    "podridão branca", "white rot", "podridão parda", "brown rot",
    "podridão de sclerotium", "sclerotium rot",
    "míldio", "mildew", "míldio pulverulento", "downy mildew",
    "oídio", "powdery mildew",
    "ferrugem", "ferrugem da folha", "leaf rust",
    "ferrugem do colmo", "stem rust", "ferrugem asiática", "asian rust",
    "ferrugem alaranjada", "orange rust",
    "sarna", "scab", "sarna da macieira", "apple scab",
    "sarna da batata", "potato scab",
    "crestamento", "blight", "crestamento bacteriano", "bacterial blight",
    "crestamento foliar", "leaf blight",
    "requeima", "late blight", "requeima da batata", "potato late blight",
    "mancha foliar", "leaf spot",
    "mancha bacteriana", "bacterial spot",
    "mancha de alternaria", "alternaria spot",
    "mancha de cercospora", "cercospora spot",
    "antracnose", "anthracnose",
    "galha", "gall", "galha da coroa", "crown gall",
    "carvão", "smut", "carvão do milho", "corn smut",
    "carvão da cana", "sugarcane smut",
    "tombamento", "damping off", "damping-off",
    "amarelecimento", "yellowing", "amarelecimento foliar", "leaf yellowing",
    "enanismo", "stunting", "nanismo", "stunt",
    "mosaico", "mosaic", "vírus do mosaico", "mosaic virus",
    "mosaico do tabaco", "tobacco mosaic",
    "mosaico da soja", "soybean mosaic",
    "encarquilhamento", "leaf curl", "enrolamento foliar", "leaf roll",
    "vassoura de bruxa", "witches broom", "witches' broom",
    "exsudação", "exudation", "exsudato", "exudate",
    "gomose", "gummosis",
    "desfolha", "defoliation", "desfolhamento",
    "estria", "streak", "estria bacteriana", "bacterial streak",
    "pústula", "pustule", "pústulas", "pustules",
    "clorose internerval", "interveinal chlorosis",
    "necrose internerval", "interveinal necrosis",

    # ============================================================
    # -- Manejo e controle --
    # ============================================================
    "fungicida", "fungicide", "fungicidas", "fungicides",
    "bactericida", "bactericide", "nematicida", "nematicide",
    "acaricida", "acaricide",
    "controle biológico", "biological control",
    "biocontrole", "biocontrol",
    "controle químico", "chemical control",
    "controle cultural", "cultural control",
    "controle integrado", "integrated control",
    "manejo integrado de doenças", "integrated disease management",
    "manejo integrado de pragas", "integrated pest management",
    "resistência varietal", "varietal resistance",
    "variedade resistente", "resistant variety", "cultivar resistente",
    "resistência genética", "genetic resistance",
    "resistência horizontal", "horizontal resistance",
    "resistência vertical", "vertical resistance",
    "resistência sistêmica adquirida", "systemic acquired resistance",
    "resistência sistêmica induzida", "induced systemic resistance",
    "tratamento de sementes", "seed treatment",
    "rotação de culturas", "crop rotation",
    "solarização", "soil solarization", "biofumigação", "biofumigation",
    "indução de resistência", "induced resistance",
    "controle alternativo", "alternative control",
    "extrato vegetal", "plant extract",
    "óleo essencial", "essential oil",
    "agente de biocontrole", "biocontrol agent",

    # Removidos: inseticida, insecticide (entomologia, não fitopatologia)

    # ============================================================
    # -- Diagnóstico e pesquisa --
    # ============================================================
    "sintomatologia", "symptomatology",
    "etiologia", "etiology",
    "isolamento de patógeno", "pathogen isolation",
    "inoculação", "inoculation", "inoculado", "inoculated",
    "inoculação artificial", "artificial inoculation",
    "reação de hipersensibilidade", "hypersensitive response",
    "detecção de patógenos", "pathogen detection",
    "teste de patogenicidade", "pathogenicity test",
    "postulados de Koch", "Koch's postulates", "postulados de koch",
    "PCR", "qPCR", "ELISA",
    "genômica", "genomics",
    "filogenia", "phylogeny", "filogenético", "phylogenetic",
    "filogeografia", "phylogeography",
    "raça fisiológica", "physiological race", "patótipo", "pathotype",
    "biotipo", "biotype",
    "variabilidade genética", "genetic variability",
    "estrutura populacional", "population structure",
    "diversidade genética", "genetic diversity",
    "análise filogenética", "phylogenetic analysis",
    "marcador molecular", "molecular marker",

    # Removidos: sequenciamento, sequencing (genérico)

    # ============================================================
    # -- Melhoramento / biotecnologia --
    # ============================================================
    "cultura de tecidos", "tissue culture",
    "melhoramento para resistência", "breeding for resistance",
    "marcadores moleculares", "molecular markers",
    "resistência transgênica", "transgenic resistance",
    "melhoramento genético", "genetic breeding",
    "seleção assistida", "marker-assisted selection",
    "piramidização", "pyramiding",
    "gene de resistência", "resistance gene", "gene R", "R gene",
    "gene de avirulência", "avirulence gene", "gene Avr", "Avr gene",
    "interação gene-a-gene", "gene-for-gene interaction",
    "silenciamento gênico", "gene silencing",
    "RNA interferente", "RNAi", "RNA interference",

    # Removidos: transgênico (genérico)

    # ============================================================
    # -- Anatomia vegetal e microbiologia --
    # ============================================================
    "micélio", "mycelium", "micelial", "mycelial",
    "conídio", "conidium", "conidia", "conidial",
    "conidióforo", "conidiophore",
    "apressório", "appressorium",
    "haustório", "haustorium",
    "hifa", "hypha", "hifas", "hyphae",
    "esporulação", "sporulation", "esporo", "spore", "esporos", "spores",
    "esporângio", "sporangium", "zoósporo", "zoospore",
    "clamidósporo", "chlamydospore",
    "teliósporo", "teliospore", "uredósporo", "uredospore", "urediniósporo",
    "picnídio", "pycnidium", "picnidiósporo", "pycnidiospore",
    "acérvulo", "acervulus",
    "peritécio", "perithecium", "pseudotécio", "pseudothecium",
    "apotécio", "apothecium", "cleistotécio", "cleistothecium",
    "ascósporo", "ascospore", "asco", "ascus",
    "basidiósporo", "basidiospore", "basídio", "basidium",
    "cloroplasto", "chloroplast",
    "estômato", "stomata", "estomatal",
    "xilema", "xylem",
    "floema", "phloem",
    "radicular", "raiz", "raízes", "roots",
    "rizosfera", "rhizosphere",
    "fotossíntese", "photosynthesis",
    "clorofila", "chlorophyll",
    "mesofilo", "mesophyll",
    "epiderme foliar", "leaf epidermis",
    "parênquima", "parenchyma",
    "estroma", "stroma",
    "esclerócio", "sclerotium", "escleródio",
    "basidiomiceto", "basidiomycete",
    "ascomiceto", "ascomycete",
    "deuteromiceto", "deuteromycete", "fungo imperfeito",
    "fungo micorrízico", "mycorrhizal fungus",
    "micorriza", "mycorrhiza", "micorrizas", "mycorrhizae",
    "endófito", "endophyte", "endofítico", "endophytic",
    "sintoma", "symptom", "sintomas", "symptoms",
    "infestação", "infestation",
    "supressivo", "suppressive", "supressão", "suppression",
    "solo supressivo", "suppressive soil",
    "antagonista", "antagonist", "antagonismo", "antagonism",
    "antibiótico", "antibiotic",
    "micoparasita", "mycoparasite", "micoparasitismo", "mycoparasitism",
    "hiperparasita", "hyperparasite",
    "entomopatógeno", "entomopathogen",
    "fitotóxico", "phytotoxic", "fitotoxicidade", "phytotoxicity",
    "micotoxina", "mycotoxin", "micotoxinas", "mycotoxins",
    "aflatoxina", "aflatoxin",
    "fumonisina", "fumonisin",
    "deoxinivalenol", "deoxynivalenol", "DON",
    "zearalenona", "zearalenone",

    # Removidos: clorofila, cloroplasto (fisiologia), apressório, acérvulo, espiroplasma,
    # protozoário, sequenciamento, transgênico, inseticida, liberibacter

    # ============================================================
    # -- Nomes científicos de patógenos importantes --
    # ============================================================
    "phytophthora", "pythium", "rhizoctonia", "fusarium", "verticillium",
    "alternaria", "cercospora", "colletotrichum", "botrytis", "sclerotinia",
    "sclerotium", "aspergillus", "penicillium", "trichoderma",
    "ustilago", "puccinia", "phragmidium", "hemileia", "melampsora",
    "erysiphe", "blumeria", "podosphaera", "golovinomyces",
    "plasmopara", "peronospora", "bremia", "albugo",
    "xanthomonas", "pseudomonas", "ralstonia", "erwinia", "agrobacterium",
    "clavibacter", "streptomyces", "bacillus", "burkholderia",
    "candidatus liberibacter",
    "tospovirus", "potyvirus", "begomovirus", "closterovirus", "ilarvirus",
    "meloidogyne", "heterodera", "pratylenchus", "globodera", "rotylenchulus",
    "xylella fastidiosa",
    "candidatus phytoplasma",
    "magnaporthe oryzae",
    "phakopsora pachyrhizi",
]