import fs from 'node:fs';
import path from 'node:path';
import { jsPDF } from 'jspdf';

const raiz = process.cwd();
const entrada = path.join(raiz, 'docs', 'GUIA-EXPOSICION-FINPRO.md');
const salida = path.join(raiz, 'docs', 'GUIA-EXPOSICION-FINPRO.pdf');
const lineas = fs.readFileSync(entrada, 'utf8').replace(/\r/g, '').split('\n');
const pdf = new jsPDF({ unit: 'mm', format: 'a4' });
const margen = 16;
const ancho = 210 - margen * 2;
const alto = 297 - margen;
let y = 20;
let enCodigo = false;

const pie = () => {
  const pagina = pdf.getNumberOfPages();
  pdf.setFont('helvetica', 'normal');
  pdf.setFontSize(8);
  pdf.setTextColor(100);
  pdf.text(`FINPRO Store · Guía de sustentación · Página ${pagina}`, 105, 288, { align: 'center' });
  pdf.setTextColor(0);
};

const nuevaPagina = () => {
  pie();
  pdf.addPage();
  y = 20;
};

const asegurar = (lineasNecesarias = 1, altoLinea = 5) => {
  if (y + lineasNecesarias * altoLinea > alto) nuevaPagina();
};

const texto = (contenido, tamano = 10, estilo = 'normal', sangria = 0, color = [0, 0, 0]) => {
  pdf.setFont('helvetica', estilo);
  pdf.setFontSize(tamano);
  pdf.setTextColor(...color);
  const partes = pdf.splitTextToSize(contenido, ancho - sangria);
  asegurar(partes.length, tamano >= 14 ? 7 : 5);
  const paso = tamano >= 14 ? 7 : 5;
  partes.forEach((parte) => {
    asegurar(1, paso);
    pdf.text(parte, margen + sangria, y);
    y += paso;
  });
  pdf.setTextColor(0);
};

lineas.forEach((linea) => {
  const limpia = linea.trim();
  if (limpia === '```text' || limpia === '```powershell' || limpia === '```') {
    enCodigo = !enCodigo;
    y += 2;
    return;
  }
  if (!limpia) {
    y += 3;
    return;
  }
  if (limpia.startsWith('# ')) {
    if (y > 30) nuevaPagina();
    texto(limpia.slice(2), 22, 'bold', 0, [17, 70, 117]);
    y += 4;
    return;
  }
  if (limpia.startsWith('## ')) {
    y += 3;
    texto(limpia.slice(3), 15, 'bold', 0, [17, 70, 117]);
    y += 2;
    return;
  }
  if (limpia.startsWith('### ')) {
    y += 2;
    texto(limpia.slice(4), 11, 'bold', 0, [42, 92, 142]);
    return;
  }
  if (enCodigo) {
    pdf.setFont('courier', 'normal');
    pdf.setFontSize(8.5);
    const partes = pdf.splitTextToSize(linea, ancho - 8);
    asegurar(partes.length, 4.5);
    partes.forEach((parte) => {
      asegurar(1, 4.5);
      pdf.setFillColor(245, 247, 250);
      pdf.rect(margen, y - 3.5, ancho, 5, 'F');
      pdf.text(parte, margen + 4, y);
      y += 4.5;
    });
    return;
  }
  if (limpia.startsWith('- ')) {
    texto(`• ${limpia.slice(2)}`, 10, 'normal', 3);
    return;
  }
  if (/^\d+\. /.test(limpia)) {
    texto(limpia, 10, 'normal', 3);
    return;
  }
  if (limpia.startsWith('|')) {
    const celdas = limpia.split('|').filter(Boolean).map((celda) => celda.trim());
    if (!celdas.some((celda) => /^-+$/.test(celda))) {
      texto(celdas.join('  |  '), 8.5, 'normal');
    }
    return;
  }
  texto(limpia.replace(/`/g, ''), 10);
});

pie();
pdf.save(salida);
console.log(`PDF generado: ${salida}`);
