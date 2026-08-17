# Resource object code (Python 3)
# Created by: object code
# Created by: The Resource Compiler for Qt version 6.11.1
# WARNING! All changes made in this file will be lost!

from PySide6 import QtCore

qt_resource_data = b"\
\x00\x00\x06\xd7\
<\
!DOCTYPE html>\x0a<\
html>\x0a<head>\x0a\x09<m\
eta http-equiv=\x22\
content-type\x22 co\
ntent=\x22text/html\
; charset=utf-8\x22\
/>\x0a\x09<title></tit\
le>\x0a\x09<meta name=\
\x22generator\x22 cont\
ent=\x22LibreOffice\
 26.2.5.2 (Linux\
)\x22/>\x0a\x09<meta name\
=\x22created\x22 conte\
nt=\x222026-07-27T1\
3:34:53.30378614\
4\x22/>\x0a\x09<meta name\
=\x22changed\x22 conte\
nt=\x222026-08-05T2\
3:11:28.89526560\
5\x22/>\x0a\x09<style typ\
e=\x22text/css\x22>\x0a\x09\x09\
@page { size: 8.\
5in 11in; margin\
: 0.79in }\x0a\x09\x09p {\
 background: tra\
nsparent; margin\
-bottom: 0.1in; \
line-height: 115\
% }\x0a\x09</style>\x0a</\
head>\x0a<body lang\
=\x22es-MX\x22 dir=\x22lt\
r\x22><p style=\x22mar\
gin-top: 0.17in;\
 margin-bottom: \
0.2in; line-heig\
ht: 100%; backgr\
ound: transparen\
t; page-break-af\
ter: avoid\x22>\x0a<fo\
nt face=\x22Liberat\
ion Sans, sans-s\
erif\x22><font size\
=\x224\x22 style=\x22font\
-size: 14pt\x22>Est\
e\x0aes un ejemplo \
de como realizar\
 una plantilla p\
ara la creaci\xc3\xb3n\
 de\x0areportes de \
ordenes, el cual\
 debe de ser en \
HTML:</font></fo\
nt></p>\x0a<ul>\x0a\x09<l\
i><p style=\x22line\
-height: 100%; m\
argin-bottom: 0i\
n\x22>ID de la orde\
n:\x0a\x09{{ orden_id \
}}</p></li>\x0a\x09<li\
><p style=\x22line-\
height: 100%; ma\
rgin-bottom: 0in\
\x22>Problema o\x0a\x09in\
strucciones de l\
a orden: {{ orde\
n_problema }}</p\
></li>\x0a\x09<li><p s\
tyle=\x22line-heigh\
t: 100%; margin-\
bottom: 0in\x22>Fec\
ha de\x0a\x09ingreso: \
{{ orden_fecha }\
}</p></li>\x0a\x09<li>\
<p style=\x22line-h\
eight: 100%; mar\
gin-bottom: 0in\x22\
>Nombre del\x0a\x09equ\
ipo: {{ equipo_n\
ombre }}</p></li\
>\x0a\x09<li><p style=\
\x22line-height: 10\
0%; margin-botto\
m: 0in\x22>Descripc\
i\xc3\xb3n\x0a\x09del equipo\
 (si tiene): {{ \
equipo_descripci\
on }}</p></li>\x0a\x09\
<li><p style=\x22li\
ne-height: 100%;\
 margin-bottom: \
0in\x22>Nombre del\x0a\
\x09cliente: {{ cli\
ente_nombre }}</\
p></li>\x0a\x09<li><p \
style=\x22line-heig\
ht: 100%; margin\
-bottom: 0in\x22>Nu\
mero de\x0a\x09tel\xc3\xa9fo\
no del cliente: \
{{ cliente_telef\
ono }}</p></li>\x0a\
\x09<li><p style=\x22m\
argin-bottom: 0i\
n; line-height: \
100%\x22>Responsabl\
e de\x0a\x09crear la o\
rden: {{ respons\
able }}</p></li>\
\x0a</ul>\x0a</body>\x0a<\
/html>\
"

qt_resource_name = b"\
\x00\x09\
\x04r\x7fC\
\x00t\
\x00e\x00m\x00p\x00l\x00a\x00t\x00e\x00s\
\x00\x14\
\x07\x16\xa1<\
\x00p\
\x00l\x00a\x00n\x00t\x00i\x00l\x00l\x00a\x00_\x00o\x00r\x00d\x00e\x00n\x00.\x00h\
\x00t\x00m\x00l\
"

qt_resource_struct = b"\
\x00\x00\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x01\
\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x02\
\x00\x00\x00\x00\x00\x00\x00\x00\
\x00\x00\x00\x18\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\
\x00\x00\x01\x9f\xd5{\xcf\xb3\
"

def qInitResources():
    QtCore.qRegisterResourceData(0x03, qt_resource_struct, qt_resource_name, qt_resource_data)

def qCleanupResources():
    QtCore.qUnregisterResourceData(0x03, qt_resource_struct, qt_resource_name, qt_resource_data)

qInitResources()
