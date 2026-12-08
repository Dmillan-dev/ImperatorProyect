from pathlib import Path
import sys
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Flowable, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import StyleSheet1, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parents[2]
DEST=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'output/pdf/IMPERATOR_Guia_operativa_AWS.pdf'
DEST.parent.mkdir(parents=True,exist_ok=True)
FONT=Path('C:/Windows/Fonts')
pdfmetrics.registerFont(TTFont('Segoe',str(FONT/'segoeui.ttf')))
pdfmetrics.registerFont(TTFont('Segoe-Bold',str(FONT/'segoeuib.ttf')))
pdfmetrics.registerFontFamily('Segoe',normal='Segoe',bold='Segoe-Bold',italic='Segoe',boldItalic='Segoe-Bold')
NAVY=colors.HexColor('#11283D');TEAL=colors.HexColor('#007F86');PALE=colors.HexColor('#ECF6F6');GRAY=colors.HexColor('#536779');AMBER=colors.HexColor('#9A6100');BORDER=colors.HexColor('#D6E4EA')
styles=StyleSheet1()
for name,size,leading,color in [('Body',9.4,13.2,NAVY),('Small',8.2,11.3,GRAY),('H',12.2,16,TEAL),('Title',30,34,NAVY),('Sub',13,17,GRAY),('Code',9.3,13,NAVY)]:
 styles.add(ParagraphStyle(name,fontName='Segoe',fontSize=size,leading=leading,textColor=color,spaceAfter=6))
styles.add(ParagraphStyle('Cell',fontName='Segoe',fontSize=9,leading=12,textColor=NAVY))
styles.add(ParagraphStyle('CellHead',fontName='Segoe-Bold',fontSize=9,leading=12,textColor=colors.white))
W=A4[0]-84

def P(text,style='Body'):return Paragraph(text,styles[style])
def heading(text):return P(text,'H')
def panel(text,bg=PALE):
 t=Table([[P(text)]],colWidths=[W]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.6,BORDER),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),3)]));return t
class Flow(Flowable):
 def __init__(self,labels):super().__init__();self.labels=labels;self.width=W;self.height=54
 def draw(self):
  gap=10;n=len(self.labels);bw=(W-gap*(n-1))/n;y=12;h=35;c=self.canv
  for i,label in enumerate(self.labels):
   x=i*(bw+gap);c.setFillColor(PALE);c.setStrokeColor(BORDER);c.roundRect(x,y,bw,h,5,fill=1,stroke=1);c.setFillColor(NAVY);c.setFont('Segoe-Bold',8.6)
   ls=label.split('\n')
   for j,l in enumerate(ls):c.drawCentredString(x+bw/2,y+h/2+(len(ls)-1)*5-10*j-3,l)
   if i<n-1:
    c.setStrokeColor(TEAL);c.line(x+bw+1,y+h/2,x+bw+gap-2,y+h/2);path=c.beginPath();path.moveTo(x+bw+gap-2,y+h/2);path.lineTo(x+bw+gap-6,y+h/2+3);path.lineTo(x+bw+gap-6,y+h/2-3);path.close();c.setFillColor(TEAL);c.drawPath(path,stroke=0,fill=1)

def footer(c,doc):
 c.saveState();c.setFillColor(TEAL);c.rect(42,A4[1]-30,W,3,fill=1,stroke=0);c.setStrokeColor(BORDER);c.line(42,36,A4[0]-42,36);c.setFont('Segoe',7.4);c.setFillColor(GRAY);c.drawString(42,23,'IMPERATOR | Daniel Millan Perez | DAM | Local / offline');c.drawRightString(A4[0]-42,23,str(doc.page)+' / 2');c.restoreState()

story=[P('IMPERATOR','Title'),P('Guía operativa del MVP y preparación AWS','Sub'),P('Revisión: 08/12/2026 | Fuente funcional: 7cfc02e | Sin despliegue cloud','Small'),Spacer(1,7),panel('<b>Objetivo:</b> que una persona entienda la decisión, las pruebas que la respaldan, quién la aprobó y qué resultado simulado se validó.'),Spacer(1,13),heading('01  La utilidad del producto'),P('Conecta hechos operativos con una recomendación calculada por código, revisión humana y un Ledger append-only. Ingeniería revisa la propuesta; Finanzas contrasta el resultado; Auditoría reconstruye la historia. La IA opcional explica, pero no decide ni ejecuta.'),Flow(['Evidencia','Recomendación','Revisión\nhumana','Ledger','Valor\nvalidado']),heading('02  Un caso demostrable'),P('<b>DRC-AOA-001:</b> reducir el coste de un asistente de onboarding con un modelo más económico y un fallback capaz. Participan ADMIN, PLATFORM_ENGINEER, FINANCE y AUDITOR.'),panel('<b>30</b> registros sintéticos &nbsp; | &nbsp; <b>19.440 EUR</b> estimados &nbsp; | &nbsp; <b>18.960 EUR</b> validados simulados'),P('Es una demostración académica: estas cifras no representan ahorro medido de un cliente.','Small'),Spacer(1,7),heading('03  Una sola entrada operativa')]
commands=[('Ver el estado',r'.\scripts\imperator.ps1 -Mode Status'),('Comprobar preparación offline',r'.\scripts\imperator.ps1 -Mode Offline'),('Ensayar, con R-20 vigente',r'.\scripts\imperator.ps1 -Mode Rehearse')]
for label,cmd in commands:
 story.append(P('<b>'+label+'</b><br/>'+cmd,'Code'))
story.extend([P('Status no inicia servicios. Offline usa Terraform y proveedor ya almacenados, backend desactivado y planes mock. Rehearse se detiene antes de crear secretos o contenedores si falta la aceptación de riesgo.','Small'),Spacer(1,6),heading('04  Estado real'),P('<b>#96/#100 integradas; CI main recuperada, 11/11 PASS.</b> Regresión del 07/12: 174 unitarios + 35 integración sobre PostgreSQL nuevo + 44 frontend. Reescaneo local del 08/12 con base almacenada del 07/12: 0 H/C corregibles y 0 secretos.'),panel('<b>R-20 aprobado:</b> 35 CVE H/C / 40 conservadores, solo local/sintético, hasta 15/12/2026 00:00 Madrid. A-S3 certificado para la versión exacta; A-S4 humana pendiente. Los residuales no se declaran corregidos.',colors.HexColor('#FFF7E7')),P('Guía completa y resultados: docs/operations/README.md y build/offline-operations/status.json. El historial y los receipts se conservan como referencia.','Small'),PageBreak(),P('AWS, cuando corresponda','Title'),P('Conservar el producto; cambiar su entorno de ejecución.','Sub'),Spacer(1,8),Flow(['Navegador\nweb','HTTPS ALB','ECS/Fargate\nNext.js + Spring','RDS PostgreSQL\nprivado']),P('La aplicación actual es web y relacional. API Gateway + Lambda + DynamoDB sería otra migración; no es necesaria para terminar este MVP.','Small'),Spacer(1,7),heading('Servicios ya previstos en el diseño')])
rows=[[P('Servicio','CellHead'),P('Qué aporta a IMPERATOR','CellHead')]]
for service,purpose in [('ALB + ACM / Route 53','Entrada HTTPS y nombre del entorno.'),('ECS / Fargate','Ejecuta los contenedores de frontend y backend existentes.'),('RDS PostgreSQL','Conserva SQL, transacciones, esquema y Ledger.'),('ECR','Publicación de imágenes inmutables por digest.'),('Secrets Manager','Credenciales separadas de propietario y aplicación.'),('CloudWatch','Logs, métricas, alarmas y diagnóstico.'),('IAM / OIDC','Acceso temporal y revisión de mínimo privilegio.'),('VPC / subredes / SG','Tareas y base privadas; rutas permitidas explícitas.')]:rows.append([P(service,'Cell'),P(purpose,'Cell')])
t=Table(rows,colWidths=[138,W-138]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,0),0.5,NAVY)]));story.extend([t,Spacer(1,10),heading('Recorrido corto hasta un piloto')])
for text in ['<b>1. Seguridad local:</b> R-20 aprobado para los cuatro digests hasta el 15/12 a las 00:00 de Madrid. No hay renovación ni transferencia automática a AWS.','<b>2. A-S3 certificado:</b> ensayo real del 08/12 PASS: API/UI, RBAC, Flyway V1-V3, persistencia y recuperación. Fuente 7cfc02e y digests registrados.','<b>3. Defensa A-S4:</b> memoria trazable, doce minutos humanos en inglés, grabación narrada y revisión académica.','<b>4. Readiness AWS:</b> resolver IAM y el plan aprobado, identidad, cuenta/región/DNS/TLS, presupuesto y teardown. Revisar y autorizar preparación y piloto por separado.']:story.append(P(text))
story.extend([Spacer(1,5),panel('<b>Preparación offline validada:</b> bootstrap y piloto pasan con mocks. R-03 ECR está corregido en el código. <b>R-04 IAM y R-05 plan/publicación siguen abiertos.</b> No se ha consultado ni creado ningún recurso AWS.'),Spacer(1,8),P('Herramientas locales: Docker Desktop, Python 3.10+, Node 24, caché npm/Playwright y Terraform 1.16.3 con AWS provider 6.65.0 almacenado. Sin descargas durante la operación offline.','Small'),P('Fuentes del proyecto: README.md, docs/operations/README.md, infra/aws/terraform y evidencia de seguridad del 07/12. Esta guía no sustituye una decisión de riesgo o la aprobación del despliegue.','Small')])
doc=SimpleDocTemplate(str(DEST),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=43,bottomMargin=48,title='IMPERATOR - Guia operativa local y AWS',author='Daniel Millan Perez')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(DEST)
