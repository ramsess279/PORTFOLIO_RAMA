"""Generate the standalone design CV using the portfolio and owner-provided skills."""
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT

ROOT = Path(__file__).resolve().parents[1]
for name, filename in [('Sans','DejaVuSans.ttf'),('Sans-Bold','DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, '/usr/share/fonts/truetype/dejavu/'+filename))
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='Sans-Bold', italic='Sans', boldItalic='Sans-Bold')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyCV',fontName='Sans',fontSize=9,leading=13,textColor=colors.HexColor('#334155'),spaceAfter=5))
styles.add(ParagraphStyle(name='NameCV',fontName='Sans-Bold',fontSize=24,leading=30,textColor=colors.HexColor('#172b35'),spaceAfter=6))
styles.add(ParagraphStyle(name='TitleCV',fontName='Sans',fontSize=12,leading=17,textColor=colors.HexColor('#256b65'),spaceAfter=8))
styles.add(ParagraphStyle(name='SectionCV',fontName='Sans-Bold',fontSize=10,leading=15,textColor=colors.HexColor('#256b65'),spaceBefore=12,spaceAfter=6))
styles.add(ParagraphStyle(name='SmallCV',fontName='Sans',fontSize=8,leading=12,textColor=colors.HexColor('#475569'),spaceAfter=5))
story=[]
def p(text,style='BodyCV'): story.append(Paragraph(text,styles[style]))
def section(text): p(text,'SectionCV')
p('RAMATOULAYE GUEYE','NameCV')
p('Designer UI/UX · Développeuse full-stack','TitleCV')
p('Dakar, Sénégal · +221 77 127 90 62 · <link href="mailto:ramatoulaye.rtg@gmail.com">ramatoulaye.rtg@gmail.com</link>','SmallCV')
p('<link href="https://portfolio-rama.vercel.app">portfolio-rama.vercel.app</link> · <link href="https://github.com/rama-lpb">github.com/rama-lpb</link>','SmallCV')
story.append(Spacer(1,7))
story.append(HRFlowable(width='100%',thickness=1,color=colors.HexColor('#cbd5e1')))
section('PROFIL')
p('Développeuse full-stack de métier, je mets mes compétences en design au service d’interfaces web et mobiles claires, ergonomiques et soignées. Sur Figma, je conçois des maquettes avec des composants réutilisables et des prototypes interactifs de bout en bout. Ma pratique du développement m’aide à relier les choix d’interface aux contraintes de réalisation.')
section('COMPÉTENCES EN DESIGN')
p('<b>Figma :</b> maquettes d’interfaces web et mobiles, composants réutilisables, cohérence visuelle et prototypage interactif de bout en bout.')
p('<b>Ergonomie et parcours :</b> organisation des contenus, hiérarchie de l’information, navigation et enchaînement des écrans pour des parcours fluides.')
p('<b>Conception et réalisation :</b> analyse des besoins, conception des interfaces et attention au responsive ; compréhension des contraintes techniques grâce au développement front-end.')
p('<b>Outils complémentaires :</b> Canva, Illustrator · React, TypeScript, HTML, CSS, Tailwind CSS.')
section('EXPÉRIENCES PERTINENTES')
p('<b>Développeuse full-stack · Digital Media Mobile</b><br/>Décembre 2025 - Aujourd’hui · Dakar')
p('Analyse des besoins métier et conception des parcours utilisateurs et des interfaces. Développement d’applications métier, intégration d’API et collaboration autour de la livraison des fonctionnalités.')
p('<b>Développeuse full-stack · Multimédia, TGI</b><br/>Juin - Juillet 2024 · Dakar')
p('Conception et développement d’une application de gestion de flotte automobile. Interfaces adaptées à plusieurs rôles et organisation des fonctionnalités de suivi des véhicules, conducteurs et missions.')
section('PROJETS WEB ET MOBILES')
p('<b>Maxit :</b> refonte de l’interface de l’application et amélioration du responsive.<br/><b>MiniBloom Store :</b> application e-commerce avec catalogue, panier et commandes.<br/><b>GP Monde :</b> application de logistique avec interfaces dédiées aux expéditeurs et transporteurs.')
section('FORMATION')
p('<b>2026 - En cours</b> · Licence 3 Développement Web/Mobile &amp; Génie Logiciel - ESP 221<br/><b>2025</b> · Développement FullStack Web/Mobile - Orange Digital Center<br/><b>2022 - 2025</b> · Licence 2 IDA - Université Cheikh Hamidou Kane<br/><b>2022 - 2024</b> · DST en Génie Informatique - ESP')
section('LANGUES')
p('Français : bilingue · Espagnol : intermédiaire · Anglais : notions')
output=ROOT/'output/pdf/CV_Ramatoulaye_Gueye_Designer.pdf'
SimpleDocTemplate(str(output),pagesize=(595.276,841.89),rightMargin=43,leftMargin=43,topMargin=35,bottomMargin=30,title='Ramatoulaye Gueye - Designer UI/UX',author='Ramatoulaye Gueye').build(story)
print(output)
