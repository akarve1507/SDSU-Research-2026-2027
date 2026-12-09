from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
T=ParagraphStyle('T',fontName='Helvetica-Bold',fontSize=17,leading=21,spaceAfter=4)
M=ParagraphStyle('M',fontName='Helvetica',fontSize=10.5,leading=14,textColor='#444444')
H=ParagraphStyle('H',fontName='Helvetica-Bold',fontSize=13,leading=16,spaceBefore=12,spaceAfter=4)
Q=ParagraphStyle('Q',fontName='Helvetica',fontSize=11.5,leading=15.5,leftIndent=22,firstLineIndent=-22,spaceAfter=5)
E=ParagraphStyle('E',fontName='Helvetica',fontSize=11.5,leading=15,leftIndent=40,spaceAfter=1)
A=ParagraphStyle('A',fontName='Helvetica-Oblique',fontSize=10,leading=13,leftIndent=22,textColor='#777777',spaceAfter=8)
ans='Answer: ______________________________________________________________'
S=[("1. Final goal of the research",[
 "1.1 What is the final goal of the research, in one or two sentences?",
 "1.2 The project title says \"Predicting Dengue Risk\". Should the paper include a dengue (disease) model, or is the mosquito population enough as the measure of dengue risk?"]),
("2. Sections of the research",[
 "2.1 Could you please outline the sections we will have? For example:",
 "__EX__",
 "2.2 Is this order correct, or would you like to add, remove or change any section?"]),
("3. Mosquito model",[
 "3.1 Which mosquito model should we use: the Vaidya–Wang model, or the version with mosquito movement (the diffusion term) that you showed on 7 December?",
 "3.2 What value of the carrying capacity C should we use?",
 "3.3 Is there real mosquito count data or dengue case data for Dhaka that we should use?"]),
("4. MINN predictions",[
 "4.1 Should the paper use the MINN with the loss you described on 7 December (equation part + data part)? Should we show both versions: trained with the equation only, and with equation + data?",
 "4.2 Which predictions and checks should we report (for example 1 and 7 days ahead, regression of errors, t-tests)?"]),
("5. Combined temperature + mosquito model",[
 "5.1 What main question should the combined section answer?"]),
("6. The paper",[
 "6.1 Should we keep the official title \"Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk\"?",
 "6.2 What format should the paper follow (journal or thesis), and is there a target journal or length?",
 "6.3 What would you like completed by the end of winter break, and when would you like the first draft?"])]
ex=["1. Temperature section","2. Temperature section with MINN predictions","3. Mosquito model","4. Mosquito model with MINN predictions","5. Combined temperature model + mosquito model"]
st=[Paragraph("Questions for Prof. Naveen K. Vaidya: Final Outline of Our Research",T),
    Paragraph("Anusha A. Karve · DiMo Lab, San Diego State University · December 2026",M),
    Paragraph("Project: Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk",M),Spacer(1,4)]
for h,qs in S:
    block=[Paragraph(h,H)]
    for q in qs:
        if q=="__EX__":
            block+= [Paragraph(e,E) for e in ex]+[Spacer(1,6)]
        else:
            block+=[Paragraph(q,Q)]
            if not q.startswith("2.1"): block.append(Paragraph(ans,A))
    st.append(KeepTogether(block))
SimpleDocTemplate('/home/claude/qpdf/Questions_for_Prof_Vaidya.pdf',pagesize=letter,leftMargin=60,rightMargin=60,topMargin=54,bottomMargin=54,title='Questions for Prof. Vaidya: Final Outline',author='Anusha A. Karve').build(st)
print('ok')
