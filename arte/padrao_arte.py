# PADRÃO DE ARTE DO JOGO. Toda criatura nova ou refeita usa este arquivo; não escrever estilo à mão em outro lugar.
# Referência: a arte dos magos (ilustração de fantasia pintada à mão, entre o realista e o desenho).
ABRE="High-end mobile fantasy game character art, painterly realistic dark fantasy illustration, "
POSE4=" Keep exactly the same three quarter view facing left, the same standing pose and the same four separate legs with four paws on the ground."
ESTILO=(" Richly hand-painted textures with fine detail, individual strands of fur, visible painted muscles and folds, crisp sharp focus, rich natural colors, "
 "strong key light from the upper left, thin cool rim light, soft readable shadows that still show the texture, sharp readable silhouette, "
 "centered, entire creature visible with margin, isolated on plain flat light grey background, no text, no smoke, no loose particles.")
# conferência obrigatória antes de mostrar (olhar ampliado)
CONFERE=("número de patas, asas, cabeças e caudas","cada pata no chão e com dedos","pescoços e cabeças nascendo do lugar certo","três quartos, virada para a esquerda, nunca de perfil",
 "textura igual à dos magos: nem foto, nem desenho chapado","sombra que deixa ver a textura, sem mancha preta","nítida, sem borrão nem emenda","sem fumaça, água ou brasa solta pintada (isso é efeito, com movimento)")
def pinta(o,texto,s,ref=None,w=720,h=656,pose=POSE4):
    d=dict(o=o,w=w,h=h,s=s,p=4,t=ABRE+texto+(pose if ref else "")+ESTILO)
    if ref:d["ref"]=ref
    return d
