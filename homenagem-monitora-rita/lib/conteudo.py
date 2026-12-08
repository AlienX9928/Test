# -*- coding: utf-8 -*-
"""
Todo o texto da homenagem. Nomes exatamente como enviados pela monitora
(sem alterar grafia nem acrescentar acentos).
"""

# --------------------------------------------------------------- o cartaz
CARTAZ = {
    # faixa preta do topo
    "faixa_topo": "FORMATURA DO 5\u00ba ANO  \u2022  \u00d4NIBUS ESCOLAR  \u2022  LINHA 7.2",
    "chamada": "UMA HOMENAGEM DA SUA MONITORA",

    # titulo em 3 linhas, todas no maior tamanho possivel (leitura de longe):
    # as duas primeiras em preto e a ultima em tarja preta com letra branca
    "titulo_linhas": ["PARAB\u00c9NS,", "TURMA DO", "5\u00ba ANO!"],

    # painel preto da mensagem (o que se le de longe)
    "painel_pequeno": "O 5\u00ba ANO TERMINA AQUI",
    "painel_grande": "A AVENTURA CONTINUA!",

    # mensagem de apoio (leitura de perto)
    "mensagem": (
        "Voc\u00eas aprenderam muito, fizeram amigos e descobriram do que s\u00e3o "
        "capazes. Levem na mochila a curiosidade e a coragem: daqui para a frente v\u00eam "
        "novas salas, novos professores e muitas hist\u00f3rias boas para viver. "
        "Foi uma honra acompanhar essa viagem de pertinho."
    ),

    # assinatura
    "assinatura_1": "Com carinho,",
    "assinatura_2": "Monitora Rita",
    "assinatura_3": "Linha 7.2",

    # enfeites com texto
    "balao": "Rumo ao 6\u00ba ano!",
    "faixa_rodape": "BOA VIAGEM, TURMA!  \u2022  O MELHOR DA VIAGEM \u00c9 QUE ELA CONTINUA",
}

# --------------------------------------------------------------- os cartões
# 16 alunos: (nome exatamente como enviado, mensagem curta e carinhosa)
ALUNOS = [
    ("Bianca Antunes da Cruz",
     "Bianca, que orgulho ver voc\u00ea concluir o 5\u00ba ano! Que a nova etapa traga "
     "muitos aprendizados, boas amizades e alegrias para guardar no cora\u00e7\u00e3o."),

    ("Breiner Henrique Maita Rondon",
     "Breiner, o 5\u00ba ano ficou para tr\u00e1s e uma aventura nova come\u00e7a agora. "
     "V\u00e1 com coragem, curiosidade e o cora\u00e7\u00e3o aberto. Parab\u00e9ns!"),

    ("Clarice Matos da Silva",
     "Clarice, voc\u00ea venceu cada desafio deste ano. Que o 6\u00ba ano seja leve, "
     "cheio de descobertas e de amizades que fazem bem."),

    ("Isabella Ribeiro de Carvalho",
     "Isabella, chegou o dia de celebrar tudo o que voc\u00ea construiu no 5\u00ba ano. "
     "Que venham novos sonhos e muitas conquistas!"),

    ("Isadora Alves Rangel Oliveira",
     "Isadora, seu esfor\u00e7o neste ano merece aplausos. Que a pr\u00f3xima etapa "
     "seja de muitas descobertas e motivos para sorrir."),

    ("Manuela Almeida da Silva Ribeiro",
     "Manuela, o 5\u00ba ano termina e uma porta nova se abre. Entre com entusiasmo "
     "e leve no cora\u00e7\u00e3o tudo o que aprendeu."),

    ("Raquel Reis Pires",
     "Raquel, parab\u00e9ns por concluir esta etapa! Que o futuro traga caminhos "
     "bonitos, professores queridos e amigos de verdade."),

    ("Sophia Lorrany dos Santos Medeiros",
     "Sophia, que alegria ver voc\u00ea chegar at\u00e9 aqui! Que a nova jornada seja "
     "repleta de descobertas e de boas risadas."),

    ("Thayllon de Lima Mota",
     "Thayllon, o 5\u00ba ano acabou, mas o melhor ainda est\u00e1 por vir. V\u00e1 em "
     "frente com coragem e acredite no seu potencial."),

    ("Arthu",
     "Arthu, parab\u00e9ns pela conclus\u00e3o do 5\u00ba ano! Que venham novos amigos, "
     "novos aprendizados e muitas conquistas para voc\u00ea."),

    ("Alice Araujo de Oliveira",
     "Alice, voc\u00ea concluiu uma etapa importante. Que o 6\u00ba ano chegue com "
     "novidades boas e dias felizes."),

    ("Ana Sophia Lisboa Magalhaes",
     "Ana Sophia, chegou o momento de comemorar! Que a nova etapa seja cheia de "
     "descobertas, amizades e alegria."),

    ("Graziely de Amorim Santos",
     "Graziely, seu empenho no 5\u00ba ano foi lindo de ver. Que o futuro traga muitos "
     "motivos para comemorar."),

    ("Heitor Luis Campos Nascimento",
     "Heitor, mais uma etapa conclu\u00edda com sucesso! Que a pr\u00f3xima jornada seja "
     "de crescimento, coragem e boas hist\u00f3rias."),

    ("Jhenneffer Silva Muniz",
     "Jhenneffer, parab\u00e9ns por tudo o que voc\u00ea conquistou no 5\u00ba ano. Que o "
     "novo caminho seja bonito e cheio de alegrias."),

    ("Zara da Silva de souza",
     "Zara, o 5\u00ba ano termina e a aventura continua. Que cada novo dia traga "
     "aprendizado, amizade e motivos para sorrir."),
]

# 5 cartões de reserva (sem nome)
RESERVA = [
    "Parab\u00e9ns por concluir o 5\u00ba ano! Que a nova etapa seja cheia de "
    "descobertas, boas amizades e muita alegria.",

    "Chegou a hora de virar a p\u00e1gina e come\u00e7ar uma aventura nova. V\u00e1 com "
    "f\u00e9, coragem e o cora\u00e7\u00e3o aberto. Boa sorte nesta jornada!",

    "Voc\u00ea chegou at\u00e9 aqui com esfor\u00e7o e dedica\u00e7\u00e3o. Que venham novos "
    "aprendizados, sonhos e conquistas. Parab\u00e9ns!",

    "Que orgulho! O 5\u00ba ano ficou para tr\u00e1s e um mundo novo se abre. "
    "Aproveite cada descoberta desta viagem.",

    "Parab\u00e9ns por esta conquista! Leve no cora\u00e7\u00e3o as amizades, os "
    "aprendizados deste ano e a certeza de que voc\u00ea \u00e9 capaz.",
]

RODAPE_CARTAO = ("Monitora Rita", "Linha 7.2")
